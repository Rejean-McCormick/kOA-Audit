"""Private, snapshot-first audit campaign. No target code execution or publishing."""
from __future__ import annotations
import argparse, collections, datetime, hashlib, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path, PurePosixPath
ASSETS=Path(__file__).resolve().parent/'campaign_assets'
FORMAT='koa.audit.campaign.v1'
TOOLROOT=Path(os.getenv('LOCALAPPDATA',str(Path.home())))/'kOA-Audit-Tools'
SKIP={'.git','node_modules','.venv','venv','__pycache__','.next','dist','build','coverage','private_evidence','reports','.koa-quality-backup'}
MAX=25*1024*1024
KNOWN={'native','gitleaks','ruff','semgrep','trivy','syft','grype','dependency-cruiser'}
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(data):return hashlib.sha256(data).hexdigest()
def write(p,v):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def git(root,*args,check=True):return subprocess.run(['git','-C',str(root),*args],stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=check)
def safe_rel(rel):
    p=PurePosixPath(rel)
    if p.is_absolute() or not p.parts or any(x in ('..','.git') or ':' in x or '\\' in x for x in p.parts):raise ValueError('Unsafe Git path')
    return p
def inside(root,p):
    return p.resolve().is_relative_to(root.resolve()) and not any(x.is_symlink() or (hasattr(x,'is_junction') and x.is_junction()) for x in [p,*p.parents] if x!=root and x.is_relative_to(root))
def snapshot(root,dest,limit,archive=False,max_bytes=2*1024**3):
    root=root.resolve()
    if not (root/'.git').exists():raise ValueError('Missing Git marker')
    if Path(os.fsdecode(git(root,'rev-parse','--show-toplevel').stdout).strip()).resolve()!=root:raise ValueError('Not root')
    head=git(root,'rev-parse','HEAD',check=False)
    status=git(root,'status','--porcelain','-z').stdout
    # Explicit working tree capture; no ignored or Git internal files.
    paths=sorted(set(os.fsdecode(x) for x in git(root,'ls-files','--cached','--others','--exclude-standard','-z').stdout.split(b'\0') if x))
    dest.mkdir(parents=True,exist_ok=False);rows=[];skipped=[];total=0
    for rel in paths:
        p=safe_rel(rel);src=root.joinpath(*p.parts)
        reason=None
        if any(x.lower() in SKIP or x.startswith('.koa-') for x in p.parts[:-1]):reason='excluded_generated_or_private_directory'
        elif not archive and p.as_posix().startswith('docs/publications/releases/'):reason='frozen_archive_excluded'
        elif not inside(root,src) or not src.is_file():reason='missing_or_link_or_non_regular'
        elif src.stat().st_size>MAX:reason='file_size_limit'
        elif len(rows)>=limit:reason='file_count_limit'
        elif total+src.stat().st_size>max_bytes:reason='checkout_byte_limit'
        if reason:skipped.append({'path':rel,'reason':reason});continue
        try:
            data=src.read_bytes()
            if len(data)>MAX:raise OSError('size limit')
            target=dest.joinpath(*p.parts);target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
            if src.stat().st_size!=len(data) or sha(src.read_bytes())!=sha(data):
                target.unlink();skipped.append({'path':rel,'reason':'concurrent_edit'});continue
            digest=sha(data);rows.append({'path':rel,'sha256':digest,'bytes':len(data)});total+=len(data)
        except OSError:skipped.append({'path':rel,'reason':'read_or_write_error'})
    return {'kind':'git_working_tree_nonignored','head':head.stdout.decode(errors='replace').strip() if head.returncode==0 else None,'dirty':bool(status),'captured_at':now(),'files':rows,'skipped':skipped,'bytes':total,'limits':{'file_bytes':MAX,'max_files':limit,'include_frozen_archive':archive,'max_bytes':max_bytes},'not_atomic_snapshot':True}
def tool(name):
    if name=='dependency-cruiser':
        pkg=TOOLROOT/'node/node_modules/dependency-cruiser/package.json'
        if pkg.is_file() and shutil.which('node'):
            j=json.loads(pkg.read_text(encoding='utf-8'));b=j.get('bin',{})
            if isinstance(b,dict):
                binpath=b.get('depcruise') or b.get('dependency-cruise') or b.get('dependency-cruiser')
                if binpath:return [shutil.which('node'),str(pkg.parent/binpath)]
        return [shutil.which('depcruise')] if shutil.which('depcruise') and os.name!='nt' else None
    for p in [TOOLROOT/'python/Scripts'/f'{name}.exe', TOOLROOT/'bin'/f'{name}.exe',TOOLROOT/'python/bin'/name]:
        if p.is_file():return [str(p)]
    if name=='sonar-scanner':
        candidates=list((TOOLROOT/'sonar').glob('*/bin/sonar-scanner.bat')) if (TOOLROOT/'sonar').is_dir() else []
        if len(candidates)==1:return [str(candidates[0])]
    f=shutil.which(name)
    if not f and os.name=='nt':
        for p in [Path(os.getenv('LOCALAPPDATA',''))/'Microsoft/WinGet/Links'/f'{name}.exe',Path(os.getenv('LOCALAPPDATA',''))/'Microsoft/WindowsApps'/f'{name}.exe']:
            if p.is_file():return [str(p)]
    return [f] if f else None
def describe(name):
    c=tool(name)
    if not c:return {'available':False}
    if name=='sonar-scanner':return {'available':True,'command':c,'status':'PRESENT_SERVER_NOT_VALIDATED'}
    try:
        args=['version'] if name in {'gitleaks','grype','syft'} else ['--version']
        p=subprocess.run(c+args,capture_output=True,stdin=subprocess.DEVNULL,timeout=20,env=environment(),shell=False)
        return {'available':True,'command':c,'version':(p.stdout or p.stderr).decode(errors='replace')[:700].strip(),'version_exit':p.returncode}
    except (OSError,subprocess.TimeoutExpired):return {'available':False,'command':c,'reason':'version_probe_failed'}
def environment():
    e=os.environ.copy()
    for k in list(e):
        if k.upper().startswith(('SEMGREP_APP_TOKEN','SONAR_TOKEN','GITHUB_TOKEN','GH_TOKEN','TRIVY_TOKEN','SYFT_REGISTRY_AUTH','GRYPE_REGISTRY_AUTH')):e.pop(k,None)
    e.update(SEMGREP_SEND_METRICS='off',SEMGREP_ENABLE_VERSION_CHECK='0',SYFT_CHECK_FOR_APP_UPDATE='false',GRYPE_CHECK_FOR_APP_UPDATE='false',GRYPE_DB_AUTO_UPDATE='false',PYTHONUTF8='1')
    return e
def run_cmd(cmd,cwd,out,write_stdout=False,timeout=1800):
    log=out.with_suffix('.stderr.txt');stdout=out if write_stdout else out.with_suffix('.stdout.txt')
    try:
        with stdout.open('wb') as so,log.open('wb') as se:
            p=subprocess.run(cmd,cwd=cwd,stdout=so,stderr=se,stdin=subprocess.DEVNULL,timeout=timeout,env=environment(),shell=False)
        return {'exit':p.returncode,'log':log.name,'stdout':stdout.name}
    except subprocess.TimeoutExpired:return {'exit':None,'status':'TIMEOUT','log':log.name}
    except OSError:return {'exit':None,'status':'ERROR_START','log':log.name}
def findings(name,j):
    if name=='gitleaks' and isinstance(j,list):
        return [{'id':x.get('RuleID'),'path':x.get('File'),'line':x.get('StartLine'),'severity':'REVIEW'} for x in j]
    if name=='ruff' and isinstance(j,list):
        return [{'id':x.get('code'),'path':x.get('filename'),'line':(x.get('location') or {}).get('row'),'severity':'REVIEW'} for x in j]
    if name=='semgrep' and isinstance(j,dict) and isinstance(j.get('results'),list):
        return [{'id':x.get('check_id'),'path':x.get('path'),'line':(x.get('start') or {}).get('line'),'severity':(x.get('extra') or {}).get('severity')} for x in j['results']]
    if name=='trivy' and isinstance(j,dict) and isinstance(j.get('Results',[]),list) and 'SchemaVersion' in j:
        return [{'id':v.get('VulnerabilityID') or v.get('ID') or v.get('RuleID'),'path':r.get('Target'),'severity':v.get('Severity'),'component':v.get('PkgName'),'version':v.get('InstalledVersion')} for r in j.get('Results',[]) for k in ('Vulnerabilities','Misconfigurations','Secrets') for v in (r.get(k) or [])]
    if name=='grype' and isinstance(j,dict) and isinstance(j.get('matches'),list):
        return [{'id':x.get('vulnerability',{}).get('id'),'severity':x.get('vulnerability',{}).get('severity'),'component':x.get('artifact',{}).get('name'),'version':x.get('artifact',{}).get('version'),'path':(x.get('artifact',{}).get('locations') or [{}])[0].get('path')} for x in j['matches']]
    if name=='dependency-cruiser' and isinstance(j,dict) and isinstance(j.get('modules'),list):
        return [{'id':x.get('rule',{}).get('name'),'path':x.get('from'),'target':x.get('to'),'severity':x.get('rule',{}).get('severity')} for x in j.get('summary',{}).get('violations',[])]
    if name=='syft' and isinstance(j,dict) and isinstance(j.get('artifacts'),list):return []
    if name=='native' and isinstance(j,dict) and j.get('format')=='koa.audit.extended.v1':
        rows=[{'id':x.get('kind'),'path':x.get('file'),'line':x.get('line'),'severity':'REVIEW'} for x in j.get('findings',[])]
        rows.extend({'id':'exact_duplicate_group','path':v[0],'target':'|'.join(v),'severity':'REVIEW'} for v in j.get('exact_duplicate_source_groups',[]) if v)
        rows.extend({'id':'python_import_cycle','path':v[0],'target':'|'.join(v),'severity':'REVIEW'} for v in j.get('python_import_cycles',[]) if v)
        return rows
    raise ValueError('Unrecognized report format')
def scan_one(name,root,out,timeout):
    path=out/(name+'.json');c=tool(name) if name!='native' else None
    if name=='native':
        from .extended_audit import scan
        j=scan(root);write(path,j);r={'exit':0}
    elif not c:return {'tool':name,'status':'UNAVAILABLE','findings_count':None},[]
    else:
        args=[];std=False
        if name=='gitleaks':args=['dir',str(root),'--config',str(ASSETS/'gitleaks.toml'),'--gitleaks-ignore-path',str(ASSETS/'empty.gitleaksignore'),'--ignore-gitleaks-allow','--redact=100','--exit-code=10','--report-format=json','--report-path',str(path)]
        elif name=='ruff':args=['check','--isolated','--no-cache','--output-format','json',str(root)];std=True
        elif name=='semgrep':
            rules=Path(os.getenv('KOA_SEMGREP_RULES',str(ASSETS/'semgrep.yml'))).resolve()
            if not rules.is_file() and not rules.is_dir():return {'tool':name,'status':'RULES_MISSING','findings_count':None},[]
            args=['scan','--config',str(rules),'--metrics','off','--disable-version-check','--json','--output',str(path),'.']
        elif name=='trivy':args=['fs','--scanners','vuln,misconfig','--offline-scan','--skip-db-update','--skip-java-db-update','--skip-check-update','--format','json','--output',str(path),str(root)]
        elif name=='syft':args=['dir:'+str(root),'-o','json='+str(path)]
        elif name=='grype':
            sbom=out/'syft.json'
            if not sbom.is_file():return {'tool':name,'status':'PREREQUISITE_MISSING_SBOM','findings_count':None},[]
            try:
                inventory=json.loads(sbom.read_bytes())
                if not isinstance(inventory.get('artifacts'),list):raise ValueError('Malformed SBOM')
            except (OSError,ValueError,AttributeError,TypeError):
                return {'tool':name,'status':'PREREQUISITE_INVALID_SBOM','findings_count':None},[]
            if not inventory['artifacts']:
                return {'tool':name,'status':'PREREQUISITE_EMPTY_SBOM','findings_count':None},[]
            args=['sbom:'+str(sbom),'-o','json'];std=True
        elif name=='dependency-cruiser':
            if not any(p.suffix.lower() in {'.js','.jsx','.ts','.tsx','.mjs','.cjs'} for p in root.rglob('*') if p.is_file()):return {'tool':name,'status':'NOT_APPLICABLE_NO_JS_TS','findings_count':None},[]
            args=['--config',str(ASSETS/'dependency-cruiser.cjs'),'--output-type','json',str(root)];std=True
        # Run outside audited checkout; explicit local configs, no shell.
        # Runner binaries themselves are trusted installation prerequisites.
        r=run_cmd(c+args,root if name=='semgrep' else out,path,std,timeout)
    r['tool']=name;r['findings_count']=None
    allowed={0,10} if name=='gitleaks' else {0,1} if name in {'ruff','dependency-cruiser'} else {0}
    if r.get('exit') not in allowed:r['status']=r.get('status','ERROR_OR_INCOMPLETE');return r,[]
    try:
        if path.stat().st_size>200*1024*1024:raise ValueError('Report too large')
        raw=path.read_bytes();j=json.loads(raw);items=findings(name,j)
        r.update(status='OBSERVATIONS_RECORDED' if items else 'NO_FINDINGS_REPORTED',findings_count=len(items),report_sha256=sha(raw),report=path.name)
        if name=='gitleaks' and r['exit']==10 and not items:r['status']='ERROR_INCONSISTENT_REPORT'
        if name=='semgrep' and j.get('errors'):r['status']='PARTIAL_ERRORS_REPORTED';r['errors_count']=len(j['errors'])
        if name=='native' and (j.get('skipped') or j.get('limits',{}).get('file_limit_reached')):r['status']='PARTIAL_LIMITS_REPORTED'
        if name=='syft':
            r['packages_reported']=len(j['artifacts'])
            r['findings_count']=None
            r['status']='INVENTORY_RECORDED' if j['artifacts'] else 'INVENTORY_EMPTY_REVIEW_REQUIRED'
        if name=='dependency-cruiser' and any(x.get('id')=='koa-unresolved' for x in items):
            r['status']='PARTIAL_UNRESOLVED_IMPORTS'
        return r,items
    except (OSError,ValueError,TypeError,KeyError):r['status']='ERROR_INVALID_OR_MISSING_REPORT';return r,[]
def normalize_path(v,root):
    if not isinstance(v,str):return ''
    s=v.replace('\\','/');base=str(root).replace('\\','/').rstrip('/')+'/'
    return s[len(base):] if s.casefold().startswith(base.casefold()) else s
def anomaly(repo,name,item,root):
    x=dict(item);x['path']=normalize_path(x.get('path'),root);x['target']=normalize_path(x.get('target'),root) if x.get('target') else None
    # Location and rule identity, not secret/source snippets; stable only while location remains stable.
    identity=sha(json.dumps([repo,name,x.get('id'),x['path'],x.get('line'),x.get('component'),x.get('version'),x.get('target')],ensure_ascii=False).encode())
    return {'id':identity,'repo':repo,'tool':name,'observation':x,'status':'REVIEW_REQUIRED'}
def update_register(path,rows,run_id):
    old=json.loads(path.read_bytes()) if path.exists() else {'format':'koa.audit.anomaly-register.v1','records':{}}
    if old.get('format')!='koa.audit.anomaly-register.v1':raise ValueError('Invalid register')
    records=old['records']
    for row in rows:
        prior=records.get(row['id'])
        if prior:
            prior['last_seen']=run_id;prior['observations']=prior.get('observations',1)+1
            # A recurrence remains visible; never automatically close or erase a human decision.
            if prior['status'] in {'RESOLVED','FALSE_POSITIVE'}:prior['reobserved_after_decision']=True
        else:records[row['id']]={**row,'first_seen':run_id,'last_seen':run_id,'observations':1,'decisions':[]}
    tmp=path.with_suffix('.tmp');write(tmp,old);os.replace(tmp,path)
def make_report(camp):
    ss=['# kOA — Private consolidated audit campaign','','Run: '+camp['id'],'','No universal score. No finding reported does not mean compliant. All conclusions are scope-bound.','','| Repository | Tool | Status | Observations |','|---|---|---|---:|']
    for r in camp['repos']:
        for t in r.get('tools',[]):ss.append(f"| {r['repo']} | {t['tool']} | {t['status']} | {t.get('findings_count') if t.get('findings_count') is not None else 'UNKNOWN'} |")
        if r.get('status')!='CAPTURED':ss.append(f"| {r['repo']} | capture | {r['status']} | UNKNOWN |")
    ss.extend(['','## Dependency inventory (Syft)','','| Repository | Packages | Status |','|---|---:|---|'])
    for r in camp['repos']:
        for t in r.get('tools',[]):
            if t.get('tool')=='syft':ss.append(f"| {r['repo']} | {t.get('packages_reported','UNKNOWN')} | {t['status']} |")
    ss.extend(['','## Axes requiring additional evidence',''])
    for x in camp['axes']:ss.append('- '+x+': REVIEW_REQUIRED / UNKNOWN until measured and interpreted.')
    ss.extend(['','## Limits','- Working-tree capture is bounded, not atomic. Exclusions and SHA-256 listed per repository.','- Detection counts are not unique vulnerabilities; multiple tools may report the same issue.','- No target tests, builds, fault tests, or database writes executed; no public release.','- External tools may have incomplete rules, dependencies, caches or OS support. Review logs and report scope.'])
    return '\n'.join(ss)+'\n'
def run(args):
    scope=json.loads(args.scope.read_bytes());repos=scope.get('repositories')
    if scope.get('status')=='REVIEW_REQUIRED_NOT_APPROVED' and not args.approve_scope:raise ValueError('C0 proposal requires explicit --approve-scope after review')
    if not isinstance(repos,list) or not repos or len(repos)>250:raise ValueError('Explicit 1..250 repo scope required')
    if any(not isinstance(row,dict) or not isinstance(row.get('repo'),str) or not isinstance(row.get('path'),str) or not re.fullmatch(r'[A-Za-z0-9_.-]+',row['repo']) for row in repos):raise ValueError('Invalid scope row')
    if len({row['repo'].casefold() for row in repos})!=len(repos):raise ValueError('Duplicate repository labels')
    if len({str(Path(row['path']).resolve()).casefold() for row in repos})!=len(repos):raise ValueError('Duplicate repository roots')
    chosen=args.tools.split(',');chosen=list(dict.fromkeys(chosen))
    if set(chosen)-KNOWN:raise ValueError('Unsupported tool')
    if 'grype' in chosen and 'syft' not in chosen:raise ValueError('Grype requires Syft in scope')
    if 'syft' in chosen and 'grype' in chosen:chosen.remove('grype');chosen.append('grype')
    root=args.out.resolve()
    for row in repos:
        p=Path(row['path']).resolve()
        if root.is_relative_to(p) or p.is_relative_to(root):raise ValueError('Private output must be separate from every checkout')
    root.mkdir(parents=True,exist_ok=False)
    camp={'rules':{'pack_assets':{p.name:sha(p.read_bytes()) for p in ASSETS.iterdir() if p.is_file()},'semgrep_custom_local_rules':bool(os.getenv('KOA_SEMGREP_RULES'))},'format':FORMAT,'id':root.name,'started_at':now(),'scope_sha256':sha(args.scope.read_bytes()),'tools':{t:describe(t) for t in chosen if t!='native'},'axes':json.loads((ASSETS/'axes.json').read_bytes()),'repos':[]}
    write(root/'campaign.json',camp);all_rows=[]
    for i,row in enumerate(repos,1):
        name=row['repo']
        if not re.fullmatch(r'[A-Za-z0-9_.-]+',name):raise ValueError('Unsafe repo label')
        r={'repo':name,'status':'UNKNOWN','tools':[]};camp['repos'].append(r)
        sub=root/(f'{i:03d}-{name}');sub.mkdir()
        try:
            copy=sub/'snapshot';man=snapshot(Path(row['path']),copy,args.max_files,args.include_frozen,args.max_bytes);write(sub/'snapshot-manifest.json',man)
            r.update(status='CAPTURED',captured_files=len(man['files']),skipped_files=len(man['skipped']),source_head=man['head'],manifest_sha256=sha((sub/'snapshot-manifest.json').read_bytes()))
            reports=sub/'reports';reports.mkdir()
            for t in chosen:
                print(f'{name}: {t}',flush=True)
                try:
                    info,items=scan_one(t,copy,reports,args.timeout);r['tools'].append(info)
                    all_rows.extend(anomaly(name,t,x,copy) for x in items)
                except Exception as e:r['tools'].append({'tool':t,'status':'ERROR','error_type':type(e).__name__,'findings_count':None})
                write(root/'campaign.json',camp)
        except (OSError,ValueError,subprocess.SubprocessError) as e:
            r.update(status='CAPTURE_ERROR',error_type=type(e).__name__)
        write(root/'campaign.json',camp)
    camp['finished_at']=now();write(root/'campaign.json',camp)
    write(root/'observations.json',all_rows);(root/'report.md').write_text(make_report(camp),encoding='utf-8')
    # Register is under private output parent, not any repository; prevent competing writers.
    reg=root.parent/'anomaly-register.json';lock=reg.with_suffix('.lock')
    try:
        with lock.open('x'):pass
    except FileExistsError:raise ValueError('Register locked; campaign reports preserved')
    try:update_register(reg,all_rows,camp['id'])
    finally:lock.unlink()
    print('Private campaign:',root)
def decide(args):
    j=json.loads(args.register.read_bytes());r=j['records'][args.id]
    if not args.reason.strip() or not args.evidence.strip():raise ValueError('Decision needs rationale and evidence reference')
    r['status']=args.status;r['decisions'].append({'at':now(),'status':args.status,'reason':args.reason,'evidence':args.evidence})
    tmp=args.register.with_suffix('.tmp');write(tmp,j);os.replace(tmp,args.register)
def import_evidence(args):
    from .extended_audit import normalize
    root=args.campaign.resolve();meta=root/'campaign.json'
    camp=json.loads(meta.read_bytes())
    if camp.get('format')!=FORMAT or not camp.get('finished_at'):raise ValueError('Campaign incomplete or unknown')
    repo=next((r for r in camp['repos'] if r['repo']==args.repo),None)
    if repo is None:raise ValueError('Repository not in campaign scope')
    result=normalize(args.kind,args.input)
    result['operator_declared_revision']=args.revision
    result['operator_declared_tool_version']=args.tool_version
    result['qualification']='IMPORTED_UNVERIFIED_TARGET_AND_CONFIGURATION'
    digest=result['input_sha256'];out=root/'imported'/f'{args.repo}-{args.kind}-{digest[:16]}.json'
    if out.exists():raise ValueError('Report already imported')
    write(out,result)
    repo['tools'].append({'tool':args.kind+'-import','status':'IMPORTED_UNVERIFIED_EVIDENCE','findings_count':len(result.get('findings',[])),'report':out.relative_to(root).as_posix(),'report_sha256':sha(out.read_bytes()),'metrics':result.get('metrics',{})})
    write(meta,camp);(root/'report.md').write_text(make_report(camp),encoding='utf-8')
    print('Imported private evidence:',out)
def public_summary(args):
    root=args.campaign.resolve();j=json.loads((root/'campaign.json').read_bytes())
    if j.get('format')!=FORMAT or not j.get('finished_at'):raise ValueError('Campaign incomplete')
    if args.out.exists():raise ValueError('Output already exists')
    if args.out.resolve().is_relative_to(root):raise ValueError('Use separate reviewed staging directory')
    grouped={}
    for r in j['repos']:
        for t in r.get('tools',[]):
            toolname=t['tool'];status=t['status']
            # Only known tool names and fixed status vocabulary from controlled campaign.
            if toolname not in KNOWN|{'semgrep-import','trivy-import','sarif-import','dependency-cruiser-import','sonar-import','coverage-import'}:raise ValueError('Unexpected tool label')
            if not re.fullmatch(r'[A-Z_]+',status):raise ValueError('Unexpected status')
            row=grouped.setdefault(toolname,{'runs':0,'runs_by_status':{},'reported_observations':0})
            row['runs']+=1;row['runs_by_status'][status]=row['runs_by_status'].get(status,0)+1
            if isinstance(t.get('findings_count'),int):row['reported_observations']+=t['findings_count']
    if input('Type AGGREGATE to stage a public count-only candidate for manual privacy review: ')!='AGGREGATE':raise ValueError('Cancelled')
    write(args.out,{'format':'koa.audit.public-campaign-aggregate.v1','scope':'aggregate_only_no_paths_no_raw_reports','repositories_in_scope':len(j['repos']),'tool_totals':grouped,'limitations':['Counts are tool observations, not unique vulnerabilities or certification.','Unknown and incomplete runs are not success.','Manual public disclosure review required.']})
    print('Candidate only; no Graph write or publication:',args.out)

def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='cmd',required=True);s.add_parser('status')
    a=s.add_parser('run');a.add_argument('--scope',type=Path,required=True);a.add_argument('--out',type=Path,required=True);a.add_argument('--tools',default='native,gitleaks,ruff,semgrep,trivy,syft,grype,dependency-cruiser');a.add_argument('--max-files',type=int,default=50000);a.add_argument('--include-frozen',action='store_true');a.add_argument('--approve-scope',action='store_true');a.add_argument('--max-bytes',type=int,default=2*1024**3);a.add_argument('--timeout',type=int,default=1800)
    a=s.add_parser('decide');a.add_argument('--register',type=Path,required=True);a.add_argument('--id',required=True);a.add_argument('--status',choices=['REVIEW_REQUIRED','CONFIRMED','FALSE_POSITIVE','ACCEPTED_RISK','RESOLVED'],required=True);a.add_argument('--reason',required=True);a.add_argument('--evidence',required=True)
    a=s.add_parser('import-evidence');a.add_argument('--campaign',type=Path,required=True);a.add_argument('--repo',required=True);a.add_argument('--kind',choices=['semgrep','trivy','sarif','dependency-cruiser','sonar','coverage'],required=True);a.add_argument('--input',type=Path,required=True);a.add_argument('--revision',required=True);a.add_argument('--tool-version',required=True)
    a=s.add_parser('public-summary');a.add_argument('--campaign',type=Path,required=True);a.add_argument('--out',type=Path,required=True)
    a=s.add_parser('ai-export',help='Export private structured AI evidence ZIP')
    from .ai_export import add_arguments, run_args
    add_arguments(a)
    args=p.parse_args()
    if args.cmd=='status':print(json.dumps({n:describe(n) for n in sorted(KNOWN-{'native'}|{'pytest','sonar-scanner','codeql','coverage'})},indent=2));return
    if args.cmd=='run':
        if not 1<=args.max_files<=200000 or not 10<=args.timeout<=7200 or not 1024<=args.max_bytes<=20*1024**3:raise ValueError('Invalid limit')
        run(args)
    elif args.cmd=='import-evidence':
        lock=args.campaign/'import.lock'
        with lock.open('x'):pass
        try:import_evidence(args)
        finally:lock.unlink()
    elif args.cmd=='public-summary':public_summary(args)
    elif args.cmd=='ai-export':run_args(args)
    else:
        lock=args.register.with_suffix('.lock')
        with lock.open('x'):pass
        try:decide(args)
        finally:lock.unlink()
if __name__=='__main__':
    try:main()
    except (OSError,ValueError,KeyError) as e:sys.exit('STOP: '+str(e))
