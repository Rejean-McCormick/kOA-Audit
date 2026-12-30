"""Offline, read-only source audit and normalized private report intake.

No source execution, package installation, external network or aggregate publication.
Run with python -m koa_audit.extended_audit.
"""
from __future__ import annotations
import argparse, ast, collections, datetime, hashlib, json, os, re, shutil, sys
import xml.etree.ElementTree as ET
from pathlib import Path

FORMAT='koa.audit.extended.v1'
SKIP={'.git','.hg','.svn','node_modules','.venv','venv','__pycache__','.next','dist','build','coverage','.koa-quality-backup','reports'}
SOURCE={'.py','.pyw','.ts','.tsx','.js','.jsx','.go','.rs','.java','.cs','.cpp','.c','.h','.rb','.php','.kt','.swift','.sql','.sh','.ps1','.html','.css'}
MAX_READ=2*1024*1024
MAX_IMPORT=100*1024*1024
TOOLS={'semgrep':'semgrep','trivy':'trivy','dependency-cruiser':'depcruise','sonar-scanner':'sonar-scanner','pytest':'pytest','ruff':'ruff','gitleaks':'gitleaks','syft':'syft','grype':'grype'}

def utc():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def finding(kind,path,detail,line=None):return {'kind':kind,'file':path,'line':line,'detail':detail}
def put_json(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():raise ValueError('Report already exists; use a new private output file')
    with path.open('x',encoding='utf-8') as out:json.dump(data,out,indent=2,ensure_ascii=False)
def safe_out(root,out):
    if out.resolve().is_relative_to(root.resolve()):raise ValueError('Output must be outside audited checkout')
def scan(root,max_files=100000):
    root=root.resolve()
    if not root.is_dir():raise ValueError('Target not a directory')
    metrics=collections.Counter(); extensions=collections.Counter(); digests=collections.defaultdict(list)
    findings=[]; skipped=[]; modules={}; imports={}; evidence=[]; edges=[]; seen=0; tests=0; source_files=0
    for parent,dirs,files in os.walk(root,followlinks=False):
        p=Path(parent)
        dirs[:]=sorted(d for d in dirs if d not in SKIP and not (p/d).is_symlink() and not (hasattr(p/d,'is_junction') and (p/d).is_junction()))
        for f in sorted(files):
            if seen>=max_files:break
            path=p/f; rel=path.relative_to(root).as_posix()
            if path.is_symlink() or not path.is_file():continue
            seen+=1
            try:
                size=path.stat().st_size;metrics['file_bytes']+=size;extensions[path.suffix.lower() or '(none)']+=1
                if path.suffix.lower() not in SOURCE:continue
                source_files+=1
                if size>MAX_READ:skipped.append({'file':rel,'reason':'size_limit'});continue
                data=path.read_bytes()
                if len(data)>MAX_READ:skipped.append({'file':rel,'reason':'size_limit'});continue
                digest=hashlib.sha256(data).hexdigest();digests[digest].append(rel);evidence.append({'file':rel,'sha256':digest})
                try:s=data.decode('utf-8-sig')
                except UnicodeDecodeError:skipped.append({'file':rel,'reason':'not_utf8'});continue
                lines=s.splitlines();metrics['source_lines']+=len(lines)
                if re.search(r'(^|/)(tests?|specs?)/|(^|/)test_|[.]test[.]|[.]spec[.]',rel,re.I):tests+=1
                for i,l in enumerate(lines,1):
                    if re.search(r'\b(TODO|FIXME|HACK)\b',l):metrics['maintenance_markers']+=1
                if path.suffix.lower() in {'.py','.pyw'}:
                    mod=rel.rsplit('.',1)[0].replace('/','.');mod=mod.removesuffix('.__init__');modules[mod]=rel
                    try:tree=ast.parse(s,filename=rel)
                    except SyntaxError as e:findings.append(finding('python_syntax',rel,e.msg,e.lineno));continue
                    targets=[]
                    for node in ast.walk(tree):
                        if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)):
                            metrics['python_functions']+=1
                            span=getattr(node,'end_lineno',node.lineno)-node.lineno+1
                            # branch count is an indicator, not McCabe complexity
                            branches=sum(isinstance(n,(ast.If,ast.For,ast.AsyncFor,ast.While,ast.Try,ast.Match,ast.IfExp)) for n in ast.walk(node))
                            if span>100 or branches>20:findings.append(finding('review_function_size_or_branches',rel,f'{node.name}: {span} lines, {branches} branch nodes',node.lineno))
                        if isinstance(node,ast.Import):targets.extend(a.name for a in node.names)
                        if isinstance(node,ast.ImportFrom) and node.level==0 and node.module:targets.append(node.module)
                    imports[mod]=targets
            except OSError as e:skipped.append({'file':rel,'reason':type(e).__name__})
        if seen>=max_files:break
    for m,targets in imports.items():
        for t in sorted(set(targets)):
            candidates=[k for k in modules if k==t or t.startswith(k+'.')]
            if candidates:edges.append({'from':modules[m],'to':modules[max(candidates,key=len)]})
    # Iterative strongly connected components, avoiding recursion limits.
    adj={p:[] for p in modules.values()}; rev={p:[] for p in adj}
    for e in edges:adj[e['from']].append(e['to']);rev[e['to']].append(e['from'])
    visited=set();order=[]
    for n in adj:
        if n in visited:continue
        stack=[(n,False)]
        while stack:
            v,exit=stack.pop()
            if exit:order.append(v);continue
            if v in visited:continue
            visited.add(v);stack.append((v,True));stack.extend((w,False) for w in adj[v] if w not in visited)
    visited=set();cycles=[]
    for n in reversed(order):
        if n in visited:continue
        stack=[n];component=[]
        while stack:
            v=stack.pop()
            if v in visited:continue
            visited.add(v);component.append(v);stack.extend(rev[v])
        if len(component)>1:cycles.append(sorted(component))
    duplicates=[v for v in digests.values() if len(v)>1]
    docs=[n for n in ('README.md','AGENTS.md','CONTRIBUTING.md','docs') if (root/n).exists()]
    return {'format':FORMAT,'generated_at':utc(),'scope':'private_local_static','target':str(root),'metrics':{'files_seen':seen,'source_files':source_files,'test_named_files':tests,**metrics},'extensions':dict(extensions),'exact_duplicate_source_groups':duplicates,'python_absolute_import_edges':edges,'python_import_cycles':cycles,'documentation_markers':docs,'findings':findings,'skipped':skipped,'source_evidence':evidence,'limits':{'max_files':max_files,'max_file_bytes':MAX_READ,'file_limit_reached':seen>=max_files,'excluded_directories':sorted(SKIP),'runtime_executed':False,'coverage_measured':False,'security_vulnerability_database_used':False},'assessment':{'security':'UNKNOWN_UNTIL_SECURITY_SCAN','functional_correctness':'UNKNOWN_UNTIL_TEST_EVIDENCE','resilience':'UNKNOWN_UNTIL_FAULT_TEST_EVIDENCE','intent_alignment':'UNKNOWN_UNTIL_REQUIREMENTS_REVIEW','data_integrity':'UNKNOWN_UNTIL_DATA_CONSTRAINT_EVIDENCE','maintainability':'STATIC_INDICATORS_ONLY','redundancy':'EXACT_FILE_DUPLICATES_ONLY','performance':'UNKNOWN_UNTIL_PROFILING','knowledge_management':'DOCUMENT_MARKERS_ONLY'}}

def normalize(kind,path):
    if path.stat().st_size>MAX_IMPORT:raise ValueError('Import size exceeds 100 MiB')
    raw=path.read_bytes(); findings=[]; metrics={}; recognized=False
    if kind=='coverage':
        if b'<!DOCTYPE' in raw.upper() or b'<!ENTITY' in raw.upper():raise ValueError('DTD/entity forbidden')
        root=ET.fromstring(raw)
        if root.tag!='coverage':raise ValueError('Expected Cobertura coverage root')
        metrics={k:root.attrib.get(k) for k in ['line-rate','branch-rate','lines-covered','lines-valid','branches-covered','branches-valid']};recognized=True
    else:
        j=json.loads(raw)
        if not isinstance(j,dict):raise ValueError('Expected JSON object')
        if kind=='semgrep' and isinstance(j.get('results'),list):
            recognized=True
            for v in j['results']:findings.append({'id':v.get('check_id'),'severity':v.get('extra',{}).get('severity'),'file':v.get('path'),'line':v.get('start',{}).get('line')})
            metrics['errors']=len(j.get('errors',[]))
        elif kind=='trivy' and isinstance(j.get('Results'),list):
            recognized=True
            for r in j['Results']:
                for k in ['Vulnerabilities','Misconfigurations','Secrets']:
                    for v in r.get(k) or []:findings.append({'id':v.get('VulnerabilityID') or v.get('ID') or v.get('RuleID'),'severity':v.get('Severity'),'target':r.get('Target'),'category':k})
        elif kind=='sarif' and isinstance(j.get('runs'),list):
            recognized=True
            for r in j['runs']:
                for v in r.get('results',[]):findings.append({'id':v.get('ruleId'),'severity':v.get('level'),'locations':v.get('locations',[])})
        elif kind=='dependency-cruiser' and isinstance(j.get('modules'),list):
            recognized=True;metrics['modules']=len(j['modules'])
            for v in j.get('summary',{}).get('violations',[]):findings.append({'id':v.get('rule',{}).get('name'),'severity':v.get('rule',{}).get('severity'),'from':v.get('from'),'to':v.get('to')})
        elif kind=='sonar' and isinstance(j.get('issues'),list):
            recognized=True
            for v in j['issues']:findings.append({'id':v.get('rule'),'severity':v.get('severity'),'file':v.get('component'),'line':v.get('line')})
            metrics['reported_total']=j.get('total')
    if not recognized:raise ValueError('Unrecognized '+kind+' report schema')
    return {'format':FORMAT,'generated_at':utc(),'scope':'private_imported_evidence','tool':kind,'input_sha256':hashlib.sha256(raw).hexdigest(),'input_bytes':len(raw),'findings':findings,'metrics':metrics,'limitations':['Imported report only; source revision, configuration, coverage, tool execution and authenticity are not independently verified. Zero findings does not establish compliance.']}
def combine(inputs):
    reports=[]
    for p in inputs:
        raw=p.read_bytes()
        if len(raw)>MAX_IMPORT:raise ValueError('Report too large')
        j=json.loads(raw)
        if j.get('format')!=FORMAT:raise ValueError('Unexpected report format')
        reports.append({'sha256':hashlib.sha256(raw).hexdigest(),'scope':j['scope'],'tool':j.get('tool','native-static'),'report':j})
    return {'format':FORMAT,'generated_at':utc(),'scope':'private_consolidated','reports':reports,'limitations':['No weighted overall maturity score inferred. Review missing evidence and scope differences.']}
def markdown(report):
    if report.get('format')!=FORMAT:raise ValueError('Unexpected report format')
    reports=[r['report'] for r in report['reports']] if report.get('scope')=='private_consolidated' else [report]
    lines=['# kOA — Private extended audit report','', 'Generated: '+report.get('generated_at','UNKNOWN'),'','No inferred overall score. Missing evidence is UNKNOWN. Imported findings are not independent verification.','']
    for i,r in enumerate(reports,1):
        lines.extend([f'## Evidence {i}: '+r.get('tool','native-static'),'','Scope: '+r['scope'],'',f'Findings recorded: {len(r.get("findings",[]))}'])
        for key,val in r.get('metrics',{}).items():
            if isinstance(val,(int,float)) or val is None:lines.append(f'- {key}: {val}')
        for key,val in r.get('assessment',{}).items():lines.append(f'- {key}: {val}')
        for key in ('exact_duplicate_source_groups','python_import_cycles','skipped'):
            if key in r:lines.append(f'- {key}: {len(r[key])}')
        lines.extend(['','Review raw private JSON for evidence details, exclusions, provenance and hashes.',''])
    return '\n'.join(lines)+'\n'

def main():
    p=argparse.ArgumentParser(description=__doc__);sp=p.add_subparsers(dest='cmd',required=True)
    sp.add_parser('status')
    a=sp.add_parser('scan');a.add_argument('root',type=Path);a.add_argument('--out',type=Path,required=True);a.add_argument('--max-files',type=int,default=100000)
    a=sp.add_parser('import');a.add_argument('kind',choices=['semgrep','trivy','sarif','dependency-cruiser','sonar','coverage']);a.add_argument('input',type=Path);a.add_argument('--out',type=Path,required=True)
    a=sp.add_parser('report');a.add_argument('input',type=Path);a.add_argument('--out',type=Path,required=True)
    a=sp.add_parser('combine');a.add_argument('inputs',type=Path,nargs='+');a.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    if args.cmd=='status':print(json.dumps({name:bool(shutil.which(exe)) for name,exe in TOOLS.items()},indent=2));return
    if args.cmd=='report':
        if args.input.stat().st_size>MAX_IMPORT:raise ValueError('Report too large')
        md=markdown(json.loads(args.input.read_bytes()))
        args.out.parent.mkdir(parents=True,exist_ok=True)
        with args.out.open('x',encoding='utf-8') as f:f.write(md)
        print('Private Markdown report:',args.out);return
    if args.cmd=='scan':
        if not 1<=args.max_files<=1000000:raise ValueError('Invalid file limit')
        safe_out(args.root,args.out);result=scan(args.root,args.max_files)
    elif args.cmd=='import':result=normalize(args.kind,args.input)
    else:result=combine(args.inputs)
    put_json(args.out,result);print('Private report:',args.out)
if __name__=='__main__':
    try:main()
    except (OSError,ValueError,KeyError,ET.ParseError) as e:sys.exit('STOP: '+str(e))
