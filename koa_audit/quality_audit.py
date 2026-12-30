"""Snapshot-bound supplementary quality audit; explicit qualification, never certification."""
from __future__ import annotations
import argparse, ast, collections, datetime, hashlib, importlib.util, json, os, re
import shutil, sqlite3, statistics, subprocess, sys, tempfile, time, zipfile
from contextlib import closing
from pathlib import Path, PurePosixPath
from xml.etree import ElementTree as ET
from . import ai_export as ae

FORMAT = 'koa.audit.quality.v1'
AXES = ('security','dependencies_and_inventory','complexity_modularity','exact_redundancy',
        'maintainability','knowledge','coverage','architecture_and_intentions','resilience',
        'performance','data_integrity','anomaly_closure','operability')
LABEL = re.compile(r'^[A-Za-z0-9_.-]{1,100}$')
SRC = {'.py','.pyw','.js','.jsx','.mjs','.cjs','.ts','.tsx','.ps1','.html','.css','.sql'}
JS = {'.js','.jsx','.mjs','.cjs','.ts','.tsx'}
DOC = {'.md','.rst','.adoc'}
MAX_FILE = 25*1024*1024
MAX_RUN = 900
STATUS = ('PASS','FAIL','BLOCKED','UNKNOWN','NOT_APPLICABLE')
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b): return hashlib.sha256(b).hexdigest()
def write(p,j): p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(j,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf8')
def read(p):return json.loads(ae.read(p))
def label(x):
    if not isinstance(x,str) or not LABEL.fullmatch(x):raise ValueError('Invalid identifier')
    return x
def rel(x):
    if not isinstance(x,str) or not x or len(x)>1024 or '\\' in x or any(ord(c)<32 for c in x):
        raise ValueError('Invalid relative path')
    p=PurePosixPath(x)
    if p.is_absolute() or any(t in ('..','.git') or ':' in t for t in p.parts) or not p.parts:
        raise ValueError('Invalid relative path')
    return p.as_posix()
def safe(x):return ae.path(x)
def numeric(x):
    return isinstance(x,(int,float)) and not isinstance(x,bool) and 0<=x<1e15
def new_directory(p):
    p=p.resolve()
    if ae.inside_git(p/'dummy'):raise ValueError('Evidence must be outside Git')
    p.mkdir(parents=True,exist_ok=False)
    return p
def counter(x):return dict(sorted(collections.Counter(x).items()))
def issue(code,path=None,**kw):
    return {'code':code,**({'path':safe(path)} if path else {}),**kw}
def sourcename(p):
    return PurePosixPath(p).suffix.lower()
def text_bytes(b):
    try:return b.decode('utf-8-sig')
    except UnicodeDecodeError:return None
def load_campaign(root):
    raw=ae.read(ae.local(root,'campaign.json'));j=json.loads(raw)
    if j.get('format')!=ae.CAMPAIGN or not j.get('finished_at'):raise ValueError('Completed campaign required')
    return j,sha(raw)
def snapshot(root,repo,i):
    name=label(repo['repo']);dr=f'{i:03d}-{name}'
    b=ae.read(ae.local(root,dr+'/snapshot-manifest.json'))
    if sha(b)!=repo.get('manifest_sha256'):raise ValueError('Manifest hash mismatch')
    m=json.loads(b)
    filemap={}
    for f in m['files']:
        p=rel(f['path'])
        if p in filemap or not ae.HEX.fullmatch(f.get('sha256','')):raise ValueError('Invalid snapshot manifest')
        filemap[p]=f
    base=ae.local(root,dr+'/snapshot')
    return base,filemap,m
def get_file(base,path,record):
    b=ae.read(ae.local(base,path),MAX_FILE)
    if sha(b)!=record['sha256'] or len(b)!=record['bytes']:raise ValueError('Snapshot content mismatch')
    return b
def module_name(path):
    p=PurePosixPath(path)
    if p.suffix not in ('.py','.pyw'):return None
    parts=list(p.with_suffix('').parts)
    if parts and parts[-1]=='__init__':parts=parts[:-1]
    return '.'.join(parts) if parts else None
def resolved_module(name,mods):
    candidates=mods.get(name,[])
    return candidates[0] if len(candidates)==1 else None
def py_edges(tree,p,mods):
    local=[];external=[];pkg=(module_name(p) or '').split('.')
    if not PurePosixPath(p).name=='__init__.py':pkg=pkg[:-1]
    for n in ast.walk(tree):
        if isinstance(n,ast.Import):names=[x.name for x in n.names];relative=False
        elif isinstance(n,ast.ImportFrom):
            relative=bool(n.level)
            if n.level:
                if n.level>len(pkg):names=[]
                else:names=['.'.join(pkg[:len(pkg)-n.level+1]+([n.module] if n.module else []))]
            else:names=[n.module or '']
            if names:names += [names[0]+'.'+a.name for a in n.names if a.name!='*']
        else:continue
        hits={resolved_module(x,mods) for x in names}-{None,p}
        for h in sorted(hits):local.append((p,h,n.lineno))
        if names and not hits and names[0]:
            top=names[0].split('.')[0]
            if relative or any(x==top or x.startswith(top+'.') for x in mods):
                external.append(issue('PY_LOCAL_IMPORT_UNRESOLVED',p,line=n.lineno))
            else:external.append(issue('PY_EXTERNAL_OR_STDLIB_IMPORT',p,line=n.lineno,module=ae.token(top)))
    return local,external
def resolve_link(p,target,files):
    # lexical normalization; no filesystem access outside the capture.
    parts=list(PurePosixPath(p).parent.parts)
    for q in target.split('/'):
        if q in ('','.'):continue
        if q=='..':
            if not parts:return None
            parts.pop()
        else:parts.append(q)
    s='/'.join(parts)
    if s in files:return s
    return s if any(x.startswith(s+'/') for x in files) else None
def js_edges(t,p,files):
    edges=[];issues=[]
    # Heuristic, limited to literal relative specifiers, not a JavaScript parser.
    rg=r'''(?:\bfrom\s*|\bimport\s*(?:\(\s*)?|\brequire\s*\(\s*)['"]([.][. /][^'"\n]*|\./[^'"\n]+)['"]'''
    for m in re.finditer(rg,t):
        dep=m[1]
        if not dep.startswith(('./','../')):continue
        line=t.count('\n',0,m.start())+1
        hits=[x for x in [dep,*[dep+e for e in sorted(JS)],*[dep+'/index'+e for e in sorted(JS)]] if resolve_link(p,x,files) in files]
        if hits:edges.append((p,resolve_link(p,hits[0],files),line))
        else:issues.append(issue('JS_RELATIVE_IMPORT_UNRESOLVED_HEURISTIC',p,line=line))
    return edges,issues
def scc(nodes,edges):
    # Iterative Kosaraju to avoid Python recursion on large graphs.
    g={n:[] for n in nodes};rg={n:[] for n in nodes}
    for a,b,_ in edges:
        if a in g and b in g:g[a].append(b);rg[b].append(a)
    visited=set();order=[]
    for n in g:
        if n in visited:continue
        stack=[(n,False)]
        while stack:
            x,done=stack.pop()
            if done:order.append(x);continue
            if x in visited:continue
            visited.add(x);stack.append((x,True));stack.extend((y,False) for y in g[x] if y not in visited)
    visited=set();cycles=[]
    for n in reversed(order):
        if n in visited:continue
        stack=[n];group=[]
        while stack:
            x=stack.pop()
            if x in visited:continue
            visited.add(x);group.append(x);stack.extend(y for y in rg[x] if y not in visited)
        if len(group)>1:cycles.append(sorted(group))
    return sorted(cycles)
class Normalize(ast.NodeTransformer):
    def visit_Constant(self,n):return ast.copy_location(ast.Constant(value=None),n)
    def visit_Name(self,n):n.id='identifier';return n
    def visit_arg(self,n):n.arg='argument';return self.generic_visit(n)
    def visit_Attribute(self,n):n.attr='attribute';return self.generic_visit(n)
    def visit_FunctionDef(self,n):n.name='function';return self.generic_visit(n)
    visit_AsyncFunctionDef=visit_FunctionDef
def static_scan(base,files,manifest,policy,repo):
    paths=set(files);source=[p for p in paths if sourcename(p) in SRC]
    py=[p for p in source if sourcename(p) in ('.py','.pyw')]
    mods=collections.defaultdict(list)
    for p in py:
        n=module_name(p)
        if n:
            mods[n].append(p)
            if n.startswith('src.'):mods[n[4:]].append(p)
    edges=[];import_hints=[];problems=[];formats=[];good=[];docs=[];doc_refs=[];fn=[];clones=collections.defaultdict(list)
    packages=[];test_files=[];source_by_dir=collections.Counter();doc_by_dir=collections.Counter()
    native_digests=collections.defaultdict(list);verified_bytes=0;start=time.perf_counter()
    for p,f in sorted(files.items()):
        try:b=get_file(base,p,f)
        except (OSError,ValueError,KeyError):problems.append(issue('MISSING_INVALID_OR_OVERSIZED_CAPTURE',p));continue
        good.append(p);verified_bytes+=len(b)
        suff=sourcename(p);pp=PurePosixPath(p);name=pp.name.lower();folder=pp.parts[0] if len(pp.parts)>1 else '.'
        if p in source:
            native_digests[f['sha256']].append(p);source_by_dir[folder]+=1
        if suff in DOC:doc_by_dir[folder]+=1
        if name.startswith('test_') or name.endswith(('_test.py','.test.ts','.spec.ts','.test.js','.spec.js','.test.tsx','.spec.tsx')) or 'tests' in pp.parts:test_files.append(p)
        # Structured format validation, no schema inference; preserve errors only as location/type.
        if suff=='.json':
            try:
                data=json.loads(b)
                formats.append({'path':safe(p),'type':'JSON','status':'PARSE_OK'})
                if name=='package.json' and isinstance(data,dict):
                    deps=[]
                    for kind in ('dependencies','devDependencies','peerDependencies','optionalDependencies'):
                        for k,v in ae.obj(data.get(kind)).items():
                            deps.append({'name':ae.token(k),'declared':ae.token(v),'kind':kind})
                    packages.append({'path':safe(p),'kind':'npm_manifest','declared':deps})
                elif name=='package-lock.json' and isinstance(data,dict):
                    packages.append({'path':safe(p),'kind':'npm_lock','entries':len(ae.obj(data.get('packages')))})
            except (ValueError,UnicodeError):formats.append({'path':safe(p),'type':'JSON','status':'PARSE_ERROR'})
        if name in ('requirements.txt','requirements-dev.txt','pyproject.toml','poetry.lock','uv.lock','pipfile','pipfile.lock','go.mod','cargo.toml','gemfile','composer.json','composer.lock'):
            item={'path':safe(p),'kind':'dependency_descriptor','sha256':f['sha256']}
            if name.startswith('requirements'):
                tt=text_bytes(b)
                if tt is not None:
                    decl=[];unparsed=0
                    for l in tt.splitlines():
                        l=l.strip()
                        if not l or l.startswith('#'):continue
                        if re.fullmatch(r'[A-Za-z0-9_.-]+(?:\[[A-Za-z0-9_., -]+\])?(?:[<>=!~]{1,3}[A-Za-z0-9_.+*,-]+)?',l):decl.append(ae.token(l))
                        else:unparsed+=1
                    item.update(declared_simple=decl,unparsed_lines=unparsed)
            packages.append(item)
        if suff=='.toml':
            try:
                import tomllib
                d=tomllib.loads(b.decode('utf8'))
                formats.append({'path':safe(p),'type':'TOML','status':'PARSE_OK'})
                if name=='pyproject.toml':
                    pr=ae.obj(d.get('project'))
                    packages.append({'path':safe(p),'kind':'python_project','declared':[ae.token(x) for x in ae.rows(pr.get('dependencies'))]})
            except (ValueError,UnicodeError):formats.append({'path':safe(p),'type':'TOML','status':'PARSE_ERROR'})
        if suff=='.xml':
            try:
                if b'<!DOCTYPE' in b.upper() or b'<!ENTITY' in b.upper():raise ValueError('DTD')
                ET.fromstring(b);state='PARSE_OK'
            except (ValueError,ET.ParseError):state='PARSE_ERROR_OR_UNSUPPORTED_DTD'
            formats.append({'path':safe(p),'type':'XML','status':state})
        if suff in ('.sqlite','.sqlite3','.db') and b.startswith(b'SQLite format 3\0'):
            # Verify a private standalone copy only. WAL companions may be omitted.
            try:
                with tempfile.TemporaryDirectory(dir=policy['_scratch']) as d:
                    q=Path(d)/'database.sqlite';q.write_bytes(b)
                    with closing(sqlite3.connect(q.as_uri()+'?mode=ro&immutable=1',uri=True,timeout=1)) as con:
                        integrity=con.execute('PRAGMA quick_check(1)').fetchone()
                        violations=con.execute('PRAGMA foreign_key_check').fetchmany(1001)
                    state='CHECK_OK' if integrity==('ok',) and not violations else 'CHECK_FAIL'
                    formats.append({'path':safe(p),'type':'SQLITE_STANDALONE','status':state,'foreign_key_violations_up_to_1001':len(violations),'wal_not_verified':True})
            except (OSError,sqlite3.Error):formats.append({'path':safe(p),'type':'SQLITE_STANDALONE','status':'BLOCKED'})
        if suff not in SRC|DOC:continue
        t=text_bytes(b)
        if t is None:problems.append(issue('TEXT_ENCODING_UNSUPPORTED',p));continue
        if suff in ('.py','.pyw'):
            try:tree=ast.parse(t,filename='<capture>')
            except (SyntaxError,ValueError,RecursionError):problems.append(issue('PY_PARSE_ERROR',p));continue
            e,h=py_edges(tree,p,mods);edges.extend(e);import_hints.extend(h)
            for n in ast.walk(tree):
                if not isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)):continue
                nodes=list(ast.walk(n));branches=sum(isinstance(x,(ast.If,ast.For,ast.AsyncFor,ast.While,ast.Try,ast.Match,ast.IfExp,ast.BoolOp)) for x in nodes)
                lines=(n.end_lineno or n.lineno)-n.lineno+1;doc=bool(ast.get_docstring(n));public=not n.name.startswith('_')
                fn.append({'path':safe(p),'line':n.lineno,'name':ae.token(n.name),'lines':lines,'branch_nodes':branches,'public_name':public,'docstring':doc,'parameters':len(n.args.args)+len(n.args.kwonlyargs)+len(n.args.posonlyargs)})
                if 35<=len(nodes)<=5000:
                    # Work on its own parsed fragment so normalization cannot mutate other functions.
                    try:
                        import copy
                        dump=ast.dump(Normalize().visit(copy.deepcopy(n)),include_attributes=False)
                        clones[sha(dump.encode())].append({'path':safe(p),'line':n.lineno,'nodes':len(nodes)})
                    except (RecursionError,ValueError):pass
        if suff in JS:
            e,h=js_edges(t,p,paths);edges.extend(e);import_hints.extend(h)
        if suff in DOC:
            links=0;broken=0
            # Markdown relative file references only; URLs, anchors and dynamic generated targets excluded.
            for m in re.finditer(r'!?\[[^\]\n]*\]\(([^)\n]+)\)',t):
                u=m[1].split('#',1)[0].strip().strip('<>')
                if not u or re.match(r'^[A-Za-z][A-Za-z0-9+.-]*:',u) or u.startswith(('/','\\','mailto:')):continue
                if ' ' in u or '%' in u:continue
                links+=1
                target=resolve_link(p,u,paths)
                if target is None:
                    broken+=1;doc_refs.append(issue('DOC_RELATIVE_TARGET_NOT_IN_CAPTURE',p,line=t.count('\n',0,m.start())+1))
            docs.append({'path':safe(p),'lines':len(t.splitlines()),'local_links_checked':links,'missing_targets':broken})
    cycles=scc(source,edges)
    docs_lower={PurePosixPath(p).name.lower() for p in paths if sourcename(p) in DOC}
    declared=ae.obj(policy.get('repositories',{}).get(repo,{}))
    boundaries=[]
    for rule in ae.rows(declared.get('forbidden_imports')):
        rid=label(rule['id']);a=rel(rule['from_prefix']);b=rel(rule['to_prefix'])
        matched=[{'from':safe(x),'to':safe(y),'line':ln} for x,y,ln in edges if (x==a or x.startswith(a+'/')) and (y==b or y.startswith(b+'/'))]
        boundaries.append({'id':rid,'match_count':len(matched),'violations':matched,'status':'VIOLATIONS_OBSERVED' if matched else 'NONE_OBSERVED_IN_RESOLVED_GRAPH'})
    required=[{'path':safe(rel(p)),'status':'PRESENT' if p in paths else 'NOT_IN_CAPTURE'} for p in ae.rows(declared.get('required_paths'))]
    return {'snapshot':{'expected_files':len(files),'verified_files':len(good),'verified_bytes':verified_bytes,'all_captured_files_verified':len(good)==len(files),'skipped_files':len(ae.rows(manifest.get('skipped'))),'not_atomic_snapshot':manifest.get('not_atomic_snapshot',True),'verification_duration_ms':round((time.perf_counter()-start)*1000,2)},
            'capture_issues':problems,'source':{'files':len(source),'by_top_directory':dict(source_by_dir),'functions':fn,'large_function_candidates':sum(x['lines']>80 or x['branch_nodes']>20 for x in fn),'public_function_docstrings':{'documented':sum(x['public_name'] and x['docstring'] for x in fn),'total':sum(x['public_name'] for x in fn)},'syntax_issues':[x for x in problems if x['code']=='PY_PARSE_ERROR']},
            'architecture':{'edges':[{'from':safe(x),'to':safe(y),'line':l} for x,y,l in sorted(set(edges))],'cycles':[[safe(p) for p in c] for c in cycles],'import_hints':import_hints,'ambiguous_python_module_count':sum(len(v)>1 for v in mods.values()),'declared_boundary_checks':boundaries,'required_paths':required,'limit':'PY_AST_AND_JS_LITERAL_RELATIVE_HEURISTIC_ONLY'},
            'redundancy':{'exact_source_groups':[[safe(p) for p in g] for g in native_digests.values() if len(g)>1],'normalized_python_function_candidates':[g for g in clones.values() if len(g)>1],'limit':'Candidate clones, not proven waste'},
            'knowledge':{'documents':docs,'by_top_directory':dict(doc_by_dir),'source_directories_without_captured_docs':sorted(safe(p) for p in source_by_dir if not doc_by_dir[p]),'readme_present':any(x.startswith('readme') for x in docs_lower),'agent_guidance_present':'agents.md' in docs_lower,'relative_link_issues':doc_refs},
            'inventory':{'descriptors':packages,'limit':'Declared descriptors, not resolved installed SBOM'},
            'data':{'format_checks':formats,'limit':'Syntax and standalone SQLite consistency, not business validity'},
            'coverage':{'test_file_candidates':[safe(p) for p in test_files],'limit':'File presence is not execution or coverage'}}

def restore_capture(base,files,target):
    start=time.perf_counter();copied=0;failed=[];size=0
    for p,f in sorted(files.items()):
        try:
            b=get_file(base,p,f);dest=ae.local(target,p);dest.parent.mkdir(parents=True,exist_ok=True)
            with dest.open('xb') as h:h.write(b)
            if sha(ae.read(dest,MAX_FILE))!=f['sha256']:raise ValueError('Copy verification failed')
            copied+=1;size+=len(b)
        except (OSError,ValueError,KeyError):failed.append(issue('RESTORE_FILE_FAILED',p))
    return {'kind':'CAPTURE_COPY_ROUNDTRIP','status':'PASS' if copied==len(files) else 'FAIL','files':copied,'expected':len(files),'bytes':size,'duration_ms':round((time.perf_counter()-start)*1000,2),'issues':failed,'limit':'Captured files only; no application restore, backups or disaster recovery attestation'}
def pointer(v,p):
    if not isinstance(p,str) or p and not p.startswith('/'):raise ValueError('JSON pointer required')
    for key in p.split('/')[1:]:
        key=key.replace('~1','/').replace('~0','~')
        v=v[int(key)] if isinstance(v,list) else v[key]
    return v
def data_rules(base,files,rules):
    results=[]
    for r in rules:
        rid=label(r['id']);p=rel(r['file']);out={'id':rid,'file':safe(p),'kind':'DECLARED_JSON_INVARIANT'}
        try:
            raw=json.loads(get_file(base,p,files[p]));data=pointer(raw,r.get('array_pointer',''))
            if not isinstance(data,list) or not all(isinstance(x,dict) for x in data):raise ValueError('Expected array of objects')
            required=[label(x) for x in ae.rows(r.get('required_fields'))]
            unique=[label(x) for x in ae.rows(r.get('unique_fields'))]
            refs=ae.rows(r.get('references'))
            checked=0;missing=duplicates=unresolved=0;seen={f:set() for f in unique};targets=[]
            for ref in refs:
                to=rel(ref['target_file']);field=label(ref['field']);target_field=label(ref['target_field'])
                other=pointer(json.loads(get_file(base,to,files[to])),ref.get('target_pointer',''))
                if not isinstance(other,list) or not all(isinstance(x,dict) for x in other):raise ValueError('Expected target records')
                targets.append((field,{json.dumps(x[target_field],sort_keys=True) for x in other}))
            for row in data:
                checked+=1
                missing+=sum(f not in row or row[f] is None for f in required)
                for f in unique:
                    if f not in row or row[f] is None:missing+=1;continue
                    v=json.dumps(row[f],sort_keys=True)
                    if v in seen[f]:duplicates+=1
                    seen[f].add(v)
                for field,t in targets:
                    if field not in row or json.dumps(row[field],sort_keys=True) not in t:unresolved+=1
            min_rows=r.get('min_rows',1)
            if not isinstance(min_rows,int) or min_rows<0:raise ValueError('Invalid min_rows')
            out.update(rows=checked,missing_fields=missing,duplicate_values=duplicates,unresolved_references=unresolved,min_rows=min_rows,status='PASS' if checked>=min_rows and not (missing+duplicates+unresolved) else 'FAIL')
        except (OSError,ValueError,KeyError,TypeError,IndexError,UnicodeError):out['status']='BLOCKED'
        results.append(out)
    return results

GUARD = """# Limited fault injection: Python socket connections outside localhost.
import socket
_orig_connect=socket.socket.connect
_orig_connect_ex=socket.socket.connect_ex
_orig_getaddrinfo=socket.getaddrinfo
def allowed(address):
    return isinstance(address,tuple) and str(address[0]).lower() in ('localhost','127.0.0.1','::1')
def connect(self,address):
    if not allowed(address):raise OSError('kOA test: injected network unavailable')
    return _orig_connect(self,address)
def connect_ex(self,address):
    if not allowed(address):return 10051
    return _orig_connect_ex(self,address)
def getaddrinfo(host,*a,**k):
    if str(host).lower() not in ('localhost','127.0.0.1','::1'):raise OSError('kOA test: injected DNS unavailable')
    return _orig_getaddrinfo(host,*a,**k)
socket.socket.connect=connect
socket.socket.connect_ex=connect_ex
socket.getaddrinfo=getaddrinfo
KOA_PY_SOCKET_FAULT_ACTIVE=True
"""
def env_for(work,guard=None):
    # Avoid inheriting common credential and application data environment variables.
    e={k:v for k,v in os.environ.items() if k.upper() in {'PATH','SYSTEMROOT','WINDIR','COMSPEC','PATHEXT','PROGRAMFILES','PROGRAMFILES(X86)','SYSTEMDRIVE','NUMBER_OF_PROCESSORS','PROCESSOR_ARCHITECTURE','LANG','LC_ALL'}}
    for k in ('HOME','USERPROFILE','APPDATA','LOCALAPPDATA','TEMP','TMP','TMPDIR'):
        d=work/'environment'/k;d.mkdir(parents=True,exist_ok=True);e[k]=str(d)
    e.update(PYTHONUTF8='1',PYTHONIOENCODING='utf-8',PYTHONDONTWRITEBYTECODE='1',PYTHONNOUSERSITE='1',CI='1',KOA_AUDIT_COPY='1')
    if guard:e['PYTHONPATH']=str(guard)
    return e
def process(args,cwd,env,timeout,log):
    started=time.perf_counter()
    # Local operator-authorized command; no shell, no production root as cwd.
    with log.open('wb') as f:
        try:
            p=subprocess.Popen(args,cwd=cwd,env=env,stdout=f,stderr=subprocess.STDOUT)
            try:rc=p.wait(timeout=timeout);state='EXITED'
            except subprocess.TimeoutExpired:
                try:
                    if os.name=='nt':
                        try:subprocess.run(['taskkill','/PID',str(p.pid),'/T','/F'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=15,check=False)
                        except (OSError,subprocess.SubprocessError):pass
                finally:
                    if p.poll() is None:p.kill()
                    p.wait()
                rc=None;state='TIMEOUT'
        except (OSError,subprocess.SubprocessError):rc=None;state='START_OR_STOP_ERROR'
    h=hashlib.sha256();size=0
    with log.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b);size+=len(b)
    return {'execution':state,'exit':rc,'duration_ms':round((time.perf_counter()-started)*1000,2),'stdout_stderr_sha256':h.hexdigest(),'log_bytes':size}
def console_summary(p):
    # Read only the final bounded output, parse counts, never copy diagnostic text.
    with p.open('rb') as f:
        f.seek(max(0,p.stat().st_size-262144))
        t=f.read().decode('utf-8',errors='replace')
    runs=re.findall(r'Ran (\d+) tests? in ([0-9.]+)s',t)
    ends=re.findall(r'(?m)^\s*(OK(?: \([^\r\n]*\))?|FAILED(?: \([^\r\n]*\))?)\s*$',t)
    if runs and ends:
        n,d=runs[-1];result={'framework':'unittest','tests':int(n),'duration_seconds':float(d),'status':'PASS' if ends[-1].startswith('OK') else 'FAIL'}
        result.update({k:int(v) for k,v in re.findall(r'(failures|errors|skipped|expected failures|unexpected successes)=(\d+)',ends[-1])})
        return result
    for line in reversed(t.splitlines()):
        pairs=re.findall(r'\b(\d+) (passed|failed|skipped|deselected|errors?|xfailed|xpassed|warnings?)\b',line)
        if pairs and (' in ' in line or line.strip().startswith('=')):
            return {'framework':'pytest',**{k:int(v) for v,k in pairs}}
    tap=re.findall(r'(?m)^\s*(?:#|ℹ)\s*(tests|pass|fail|skipped)\s+(\d+)\s*$',t)
    if tap:return {'framework':'node-test',**{k:int(v) for k,v in tap}}
    return None
def coverage_projection(p,copy_root):
    v=read(p);out=[]
    for file,report in ae.obj(v.get('files')).items():
        fp=Path(file)
        if fp.is_absolute():
            try:file=fp.resolve().relative_to(copy_root.resolve()).as_posix()
            except ValueError:continue
        file=file.replace('\\','/')
        try:file=rel(file)
        except ValueError:continue
        summary=ae.numeric(report.get('summary'))
        out.append({'path':safe(file),'summary':summary,'missing_lines':[n for n in ae.rows(report.get('missing_lines')) if isinstance(n,int)],'missing_branches':[[k for k in edge if isinstance(k,int)] for edge in ae.rows(report.get('missing_branches')) if isinstance(edge,list)]})
    prod=[r for r in out if not any(x in ('tests','test') for x in PurePosixPath(r['path']).parts[:-1]) and not PurePosixPath(r['path']).name.startswith('test_')]
    totals={k:sum(r['summary'].get(k,0) for r in prod) for k in ('num_statements','covered_lines','missing_lines','num_branches','covered_branches','missing_branches')}
    totals['line_percent']=round(100*totals['covered_lines']/totals['num_statements'],2) if totals['num_statements'] else None
    totals['branch_percent']=round(100*totals['covered_branches']/totals['num_branches'],2) if totals['num_branches'] else None
    return {'totals':ae.numeric(v.get('totals')),'files':out,'production_candidate_totals':totals,'qualification':'EXECUTED_COPY_SCOPE_ONLY_TEST_PATHS_HEURISTIC'}
def execution_case(case,base,files,temp,python,node,logs_root):
    cid=label(case['id']);axis=label(case['axis'])
    if axis not in AXES:raise ValueError('Unknown execution axis')
    mode=case.get('mode');out={'id':cid,'axis':axis,'mode':mode,'status':'BLOCKED','case_sha256':sha(json.dumps(case,sort_keys=True).encode())}
    if mode not in ('coverage','test','benchmark','python_network_fault','restore','smoke'):raise ValueError('Unknown case mode')
    if not case.get('enabled'):out['reason']='NOT_ENABLED';return out
    exe=case.get('executable','python')
    if exe not in ('python','node'):raise ValueError('Only explicitly selected Python or Node executable supported')
    executable=python if exe=='python' else node
    if not executable or not Path(executable).is_file():out['reason']='INTERPRETER_UNAVAILABLE';return out
    args=case.get('args')
    if not isinstance(args,list) or not args or not all(isinstance(x,str) and 0<len(x)<=2000 and '\0' not in x for x in args):raise ValueError('Invalid argument vector')
    timeout=case.get('timeout_seconds',180)
    if not isinstance(timeout,int) or not 1<=timeout<=MAX_RUN:raise ValueError('Invalid timeout')
    expected=case.get('expected_exit',0)
    if not isinstance(expected,int):raise ValueError('Invalid expected exit')
    loops=case.get('repeats',3 if mode=='benchmark' else 1)
    if not isinstance(loops,int) or not 1<=loops<=10:raise ValueError('Invalid number of repetitions')
    if mode=='coverage' and exe!='python':raise ValueError('Python coverage case expected')
    if mode=='python_network_fault' and exe!='python':raise ValueError('Python network guard only supports Python')
    if mode=='python_network_fault' and any(x in ('-I','-S','-E','--isolated') for x in args):raise ValueError('Interpreter flags could disable fault guard')
    samples=[];coverage=None
    for i in range(loops):
        with tempfile.TemporaryDirectory(prefix='case-',dir=temp) as d:
            work=Path(d);copy=work/'checkout';copy.mkdir()
            restore=restore_capture(base,files,copy)
            if restore['status']!='PASS':out['reason']='CAPTURE_COPY_FAILED';return out
            guard=None
            if mode=='python_network_fault':
                guard=work/'guard';guard.mkdir();(guard/'sitecustomize.py').write_text(GUARD,encoding='utf8')
            env=env_for(work,guard)
            cwd=copy
            if case.get('cwd'):
                cwd=ae.local(copy,rel(case['cwd']))
                if not cwd.is_dir():out['reason']='CASE_CWD_NOT_CAPTURED';return out
            # The guard itself must be active before interpreting an application test.
            if guard:
                probe=process([executable,'-c',"import sitecustomize; assert sitecustomize.KOA_PY_SOCKET_FAULT_ACTIVE; import socket; s=socket.socket(); assert s.connect_ex(('192.0.2.1',80))==10051"],cwd,env,10,work/'guard-check.txt')
                if probe['exit']!=0:out['reason']='FAULT_GUARD_NOT_ACTIVE';return out
            cmd=[executable,*args]
            if mode=='coverage':
                cov=work/'.coverage';source=case.get('source','.')
                if not isinstance(source,str) or len(source)>400:raise ValueError('Invalid coverage source')
                cmd=[executable,'-m','coverage','run','--branch','--data-file',str(cov),'--source',source,*args]
            sample=process(cmd,cwd,env,timeout,work/'console.txt')
            private=logs_root/cid/f'{i+1:02d}';private.mkdir(parents=True,exist_ok=False)
            shutil.copyfile(work/'console.txt',private/'console.txt')
            sample['test_summary']=console_summary(work/'console.txt')
            samples.append(sample)
            if mode=='coverage' and (work/'.coverage').is_file():
                cv=process([executable,'-m','coverage','json','--data-file',str(work/'.coverage'),'-o',str(work/'coverage.json')],cwd,env,60,work/'coverage-log.txt')
                if cv['exit']==0 and (work/'coverage.json').is_file():
                    try:
                        coverage=coverage_projection(work/'coverage.json',copy)
                        shutil.copyfile(work/'coverage.json',private/'coverage.json')
                    except (OSError,ValueError,KeyError,TypeError):coverage=None
    out['samples']=samples
    ok=all(x['execution']=='EXITED' and x['exit']==expected for x in samples)
    out['status']='PASS' if ok else 'FAIL'
    if any(x['execution']!='EXITED' for x in samples):out['status']='BLOCKED'
    min_tests=case.get('min_tests')
    if min_tests is not None:
        if not isinstance(min_tests,int) or min_tests<1:raise ValueError('Invalid minimum test count')
        for sample in samples:
            t=sample.get('test_summary') or {}
            count=t.get('tests')
            if count is None and ('passed' in t or 'failed' in t):count=sum(t.get(k,0) for k in ('passed','failed','skipped','errors','error','xfailed','xpassed'))
            if count is None or count<min_tests:
                out['status']='BLOCKED';out['reason']='MINIMUM_TEST_COUNT_NOT_ESTABLISHED'
    if mode=='coverage':
        out['coverage']=coverage
        if coverage is None:out['status']='BLOCKED';out['reason']='NO_COVERAGE_REPORT'
        elif not coverage['files']:out['status']='BLOCKED';out['reason']='EMPTY_COVERAGE_REPORT'
    if mode=='benchmark':
        durations=[x['duration_ms'] for x in samples]
        out['median_ms']=round(statistics.median(durations),2);out['min_ms']=min(durations);out['max_ms']=max(durations)
        limit=case.get('max_median_ms')
        if limit is not None and not numeric(limit):raise ValueError('Invalid performance threshold')
        out['max_median_ms']=limit
        if ok and out['status']=='PASS':out['status']='MEASURED_NO_THRESHOLD' if limit is None else ('PASS' if out['median_ms']<=limit else 'FAIL')
        out['limit']='Wall-clock command including interpreter startup; fresh copy per repetition; not production load'
    if case.get('repeatable_output_expected') and ok:
        out['output_digest_identical']=len({x['stdout_stderr_sha256'] for x in samples})==1
        if not out['output_digest_identical']:out['status']='FAIL'
    out['limit']=out.get('limit','Operator-approved command exit status only; scenario assertions must be reviewed')
    if guard:out['limit']='Python socket/DNS fault guard, not OS network isolation; external/native/subprocesses may bypass'
    return out

def load_policy(path):
    if path is None:return {'format':'koa.audit.quality-policy.v1','repositories':{},'cases':[],'cross_repository':[]},None
    raw=ae.read(path,2*1024*1024);j=json.loads(raw)
    if j.get('format')!='koa.audit.quality-policy.v1':raise ValueError('Unknown quality policy')
    if not isinstance(j.get('repositories'),dict) or not isinstance(j.get('cases'),list):raise ValueError('Invalid policy')
    keys=set()
    for c in j['cases']:
        k=(label(c['repo']),label(c['id']))
        if k in keys:raise ValueError('Duplicate case identifier')
        keys.add(k)
    return j,sha(raw)
def review_records(path,repos):
    if not path:return [],None
    raw=ae.read(path,2*1024*1024);j=json.loads(raw)
    if j.get('format')!='koa.audit.quality-review.v1':raise ValueError('Unknown review format')
    result=[]
    keys=set()
    for r in j['reviews']:
        repo=label(r['repo']);axis=label(r['axis']);rid=label(r['id']);status=r['status']
        if repo not in repos|{'ecosystem'} or axis not in AXES or status not in STATUS:raise ValueError('Invalid review record')
        if (repo,axis,rid) in keys:raise ValueError('Duplicate review record')
        keys.add((repo,axis,rid))
        if status in ('PASS','FAIL','NOT_APPLICABLE') and (not isinstance(r.get('evidence'),str) or not r['evidence'].strip() or not isinstance(r.get('rationale'),str) or not r['rationale'].strip()):raise ValueError('Qualified decision needs evidence and rationale')
        result.append({'repo':repo,'axis':axis,'id':rid,'operator_status':status,'qualification':'OPERATOR_DECLARED_UNVERIFIED','evidence_sha256':sha(str(r.get('evidence','')).encode()),'rationale_sha256':sha(str(r.get('rationale','')).encode())})
    return result,sha(raw)
def imported_reports(config,names):
    result=[]
    ids=set()
    for r in ae.rows(config.get('evidence_imports')):
        repo=label(r['repo']);rid=label(r['id']);axis=label(r['axis']);kind=r.get('kind')
        if repo not in names or axis not in AXES or (repo,rid) in ids:raise ValueError('Invalid external evidence target')
        ids.add((repo,rid));out={'repo':repo,'id':rid,'axis':axis,'kind':kind,'status':'IMPORTED_UNVERIFIED_EVIDENCE','declared_revision':ae.token(r.get('revision')),'declared_tool':ae.token(r.get('tool'))}
        try:
            raw=ae.read(Path(r['file']),50*1024*1024);out['input_sha256']=sha(raw)
            if kind=='lcov':
                report=[];current=None
                for line in raw.decode('utf-8-sig').splitlines():
                    if line.startswith('SF:'):
                        if current is not None:raise ValueError('LCOV record not ended')
                        current={'path':safe(line[3:]),'missing_lines':[],'missing_branches':[]}
                    elif line=='end_of_record':
                        if current is None:raise ValueError('LCOV invalid record')
                        report.append(current);current=None
                    elif current is not None and re.fullmatch(r'(LF|LH|BRF|BRH|FNF|FNH):[0-9]+',line):
                        key,value=line.split(':');current[key]=int(value)
                    elif current is not None and re.fullmatch(r'DA:[0-9]+,0(?:,[^,]+)?',line):current['missing_lines'].append(int(line[3:].split(',')[0]))
                    elif current is not None and line.startswith('BRDA:') and line.rsplit(',',1)[-1] in ('0','-'):
                        vals=line[5:].split(',')
                        if len(vals)==4 and all(v.isdigit() for v in vals[:3]):current['missing_branches'].append([int(v) for v in vals[:3]])
                if current is not None or not report:raise ValueError('LCOV incomplete')
                out['projection']={'files':report,'totals':{k:sum(f.get(k,0) for f in report) for k in ('LF','LH','BRF','BRH','FNF','FNH')}}
            elif kind=='junit':
                if b'<!DOCTYPE' in raw.upper() or b'<!ENTITY' in raw.upper():raise ValueError('DTD')
                xml=ET.fromstring(raw);cases=[]
                for t in xml.iter('testcase'):
                    state=next((k.upper() for k in ('failure','error','skipped') if t.find(k) is not None),'PASSED')
                    cases.append({**ae.fields(t.attrib,('classname','name','time')),'state':state})
                if not cases:raise ValueError('No test cases')
                out['projection']={'cases':cases,'counts':counter(t['state'] for t in cases)}
            elif kind=='cobertura':
                if b'<!DOCTYPE' in raw.upper() or b'<!ENTITY' in raw.upper():raise ValueError('DTD')
                xml=ET.fromstring(raw)
                if xml.tag!='coverage':raise ValueError('Expected cobertura')
                classes=[]
                for t in xml.iter('class'):
                    lines=[{'line':int(x.attrib['number']),'hits':int(x.attrib['hits'])} for x in t.findall('./lines/line')]
                    classes.append({'path':safe(t.get('filename')),'lines':lines})
                if not classes:raise ValueError('No cobertura classes')
                out['projection']={'totals':{k:float(v) for k,v in xml.attrib.items() if k in ('line-rate','branch-rate','lines-covered','lines-valid','branches-covered','branches-valid') and re.fullmatch(r'[0-9]+(?:[.][0-9]+)?',v)},'classes':classes}
            elif kind=='metrics-v1':
                data=json.loads(raw)
                if data.get('format')!='koa.audit.scenario-metrics.v1':raise ValueError('Invalid metrics format')
                metrics=[]
                for item in data['metrics']:
                    name=label(item['id']);unit=label(item['unit']);value=item['value']
                    if not numeric(value):raise ValueError('Invalid metric')
                    limit=item.get('maximum')
                    if limit is not None and not numeric(limit):raise ValueError('Invalid maximum')
                    metrics.append({'id':name,'unit':unit,'value':value,'declared_maximum':limit,'within_declared_maximum':None if limit is None else value<=limit})
                if not metrics:raise ValueError('Empty metrics')
                out['projection']={'metrics':metrics}
            else:raise ValueError('Unsupported report format')
        except (OSError,ValueError,KeyError,TypeError,UnicodeError,ET.ParseError):
            out['status']='BLOCKED_INVALID_OR_MISSING_IMPORT'
        result.append(out)
    return result

def axis_rows(rep,static,restore,runs,rules,reviews):
    tools={t['tool']:t.get('status','UNKNOWN') for t in rep.get('tools',[])}
    statuses=collections.defaultdict(list)
    for c in runs:statuses[c['axis']].append({'id':c['id'],'status':c['status']})
    for r in reviews:statuses[r['axis']].append({'id':r['id'],'operator_status':r['operator_status'],'qualification':r['qualification']})
    notes={
      'security':('Existing Gitleaks/Semgrep/Trivy/Grype observations; verify residuals, authorization, threat model and active controls.', ['gitleaks','semgrep','trivy','grype']),
      'dependencies_and_inventory':('Existing Syft/Trivy/Grype plus declared descriptor fallback; declarations are not resolved inventory.', ['syft','trivy','grype','dependency-cruiser']),
      'complexity_modularity':('Function size, branch nodes, resolved import edges and cycles; review architecture.', ['native','dependency-cruiser']),
      'exact_redundancy':('Exact hashes and normalized Python function clone candidates; determine intention.', ['native']),
      'maintainability':('Ruff plus Python function and syntax indicators, no measured debt cost.', ['ruff','native','sonar-import']),
      'knowledge':('Document inventory, local links, named public function docstrings; review semantic accuracy and transferability.', []),
      'coverage':('Test candidates and approved measured execution; no full cross-language coverage inferred.', ['coverage-import']),
      'architecture_and_intentions':('Resolved graph and declared boundary/required-path policy; review C0 contracts and intentions.', ['dependency-cruiser']),
      'resilience':('Approved fault scenarios only; outage/restart/recovery claims need real scoped assertions.', []),
      'performance':('Approved repeatable scenario timings and explicit thresholds; no production load claim.', []),
      'data_integrity':('JSON/TOML/XML parse, standalone SQLite and declared JSON invariants; no business validity inferred.', []),
      'anomaly_closure':('Existing register is exported separately; qualified human decisions required, recurrence not closure.', []),
      'operability':('Capture restore roundtrip and approved operations scenarios; not a disaster recovery certification.', [])
    }
    static_axes={'dependencies_and_inventory','complexity_modularity','exact_redundancy','maintainability','knowledge','coverage','architecture_and_intentions','data_integrity'}
    rows=[]
    healthy={'OBSERVATIONS_RECORDED','NO_FINDINGS_REPORTED','INVENTORY_RECORDED','NOT_APPLICABLE_NO_JS_TS','IMPORTED_UNVERIFIED_EVIDENCE'}
    for axis in AXES:
        explanation,names=notes[axis];selected={n:tools.get(n,'NOT_RECORDED') for n in names}
        available=bool(static and axis in static_axes) or any(v in healthy for v in selected.values()) or bool(statuses[axis]) or axis=='operability' and restore is not None
        row={'axis':axis,'status':'EVIDENCE_AVAILABLE_REVIEW_REQUIRED' if available else 'UNKNOWN',
             'existing_tool_status':selected,'scenarios_and_reviews':statuses[axis],'scope_limit':explanation}
        if any(v not in healthy for v in selected.values() if v!='NOT_RECORDED') or (static and not static['snapshot']['all_captured_files_verified'] and axis in static_axes):row['status']='PARTIAL_REVIEW_REQUIRED'
        if axis in ('coverage','resilience','performance') and not any(x.get('status') in ('PASS','FAIL','MEASURED_NO_THRESHOLD') for x in statuses[axis]) and not any(v=='IMPORTED_UNVERIFIED_EVIDENCE' for v in selected.values()):row['status']='UNKNOWN_NO_EXECUTED_SCENARIO'
        if axis=='data_integrity':row['declared_invariants']=len(rules)
        if axis=='operability':row['capture_restore_status']=restore['status'] if restore else 'NOT_RUN'
        rows.append(row)
    return rows
def cross_checks(config,index):
    out=[]
    for c in ae.rows(config.get('cross_repository')):
        rid=label(c['id']);kind=c.get('kind')
        if kind not in ('required_paths','equal_sha256'):raise ValueError('Unknown cross-repo check')
        candidates=[];hashes=[];known=True
        for r in c['members']:
            repo=label(r['repo']);p=rel(r['path']);f=index.get(repo,{}).get(p)
            candidates.append({'repo':repo,'path':safe(p),'captured':bool(f)})
            if f:hashes.append(f['sha256'])
            else:known=False
        if len(candidates)<2:raise ValueError('Cross-repo check needs at least two members')
        result='BLOCKED_OR_PATH_NOT_CAPTURED' if not known else ('PASS' if kind=='required_paths' or len(set(hashes))==1 else 'FAIL')
        out.append({'id':rid,'kind':kind,'status':result,'members':candidates})
    return out
def run(campaign,out,policy_path=None,review_path=None,execute=False,python=None,node=None,restore=True):
    root=campaign.resolve();j,campaign_hash=load_campaign(root)
    obs_bytes=ae.read(ae.local(root,'observations.json'));obs=json.loads(obs_bytes)
    if not isinstance(obs,list):raise ValueError('Invalid observations')
    out=out.resolve()
    if out.is_relative_to(root):raise ValueError('Use a separate evidence directory')
    out=new_directory(out)
    policy,policy_hash=load_policy(policy_path)
    names={label(r['repo']) for r in j['repos']}
    if len(names)!=len(j['repos']):raise ValueError('Duplicate repository')
    if set(policy.get('repositories',{}))-names or any(c['repo'] not in names for c in policy['cases']):raise ValueError('Policy repository outside campaign scope')
    reviews,review_hash=review_records(review_path,names)
    external=imported_reports(policy,names)
    report_files=[];repos=[];index={};policy['_scratch']=str(out)
    started=now()
    for i,repo in enumerate(j['repos'],1):
        name=repo['repo'];print('Quality audit:',name,flush=True)
        rr={'repo':name,'status':'CAPTURE_UNAVAILABLE','manifest_sha256':repo.get('manifest_sha256'),'static':None,'restore':None,'scenarios':[],'invariants':[]}
        if repo.get('status')=='CAPTURED':
            try:
                base,files,m=snapshot(root,repo,i)
                rr['static']=static_scan(base,files,m,policy,name)
                bad={x.get('path') for x in rr['static']['capture_issues'] if x['code']=='MISSING_INVALID_OR_OVERSIZED_CAPTURE'}
                index[name]={p:f for p,f in files.items() if safe(p) not in bad}
                rr['status']='MEASURED' if rr['static']['snapshot']['all_captured_files_verified'] else 'PARTIAL'
                if restore:
                    with tempfile.TemporaryDirectory(prefix='restore-',dir=out) as d:
                        rr['restore']=restore_capture(base,files,Path(d))
                rr['invariants']=data_rules(base,files,ae.rows(policy.get('repositories',{}).get(name,{}).get('json_invariants')))
                for c in policy['cases']:
                    if c['repo']!=name:continue
                    if execute:rr['scenarios'].append(execution_case(c,base,files,out,python,node,out/'private-logs'/name))
                    else:rr['scenarios'].append({'id':label(c['id']),'axis':label(c['axis']),'mode':c.get('mode'),'status':'BLOCKED','reason':'EXECUTION_NOT_APPROVED'})
            except (OSError,ValueError,KeyError,TypeError,RecursionError) as e:
                rr['status']='PARTIAL_OR_BLOCKED';rr['error_type']=type(e).__name__
        rr['reviews']=[r for r in reviews if r['repo']==name]
        rr['imported_reports']=[r for r in external if r['repo']==name]
        rr['axis_status']=axis_rows(repo,rr['static'],rr['restore'],rr['scenarios'],rr['invariants'],rr['reviews'])
        for a in rr['axis_status']:
            im=[{'id':r['id'],'status':r['status']} for r in rr['imported_reports'] if r['axis']==a['axis']]
            a['imported_reports']=im
            if im and a['status'].startswith('UNKNOWN') and any(x['status']=='IMPORTED_UNVERIFIED_EVIDENCE' for x in im):a['status']='IMPORTED_EVIDENCE_REVIEW_REQUIRED'
        # Observations only: never classify secrets or findings by absence of message.
        local_obs=[r for r in obs if r.get('repo')==name]
        rr['observation_counts']=counter(r['tool'] for r in local_obs)
        groups=collections.Counter((str(r.get('tool')),str(ae.obj(r.get('observation')).get('id')),str(ae.obj(r.get('observation')).get('severity'))) for r in local_obs)
        rr['residual_groups']=[{'tool':ae.token(k[0]),'rule':ae.token(k[1]),'severity':ae.token(k[2]),'count':v,'qualification':'UNIQUE_DEFECT_COUNT_NOT_ESTABLISHED'} for k,v in sorted(groups.items())]
        namefile=f'{i:03d}-{name}.json';write(out/namefile,rr)
        report_files.append({'path':namefile,'sha256':sha((out/namefile).read_bytes())})
        repos.append({'repo':name,'report':namefile,'status':rr['status'],'axes':[{'axis':a['axis'],'status':a['status']} for a in rr['axis_status']]})
    if load_campaign(root)[1]!=campaign_hash or sha(ae.read(ae.local(root,'observations.json')))!=sha(obs_bytes):raise ValueError('Campaign changed during measurement; export blocked')
    glob=collections.defaultdict(list)
    for n,items in index.items():
        for p,f in items.items():
            if sourcename(p) in SRC:glob[f['sha256']].append({'repo':n,'path':safe(p)})
    cross_dupes=[{'sha256':h,'members':v} for h,v in sorted(glob.items()) if len({x['repo'] for x in v})>1]
    summary={'format':FORMAT,'campaign_id':j['id'],'campaign_sha256':campaign_hash,'observations_sha256':sha(obs_bytes),'scope_sha256':j.get('scope_sha256'),'started_at':started,'finished_at':now(),'policy_sha256':policy_hash,'review_sha256':review_hash,'execution_approved':bool(execute),'repos':repos,'cross_repository_contracts':cross_checks(policy,index),'cross_repository_exact_source_duplicates':cross_dupes,'ecosystem_reviews':[r for r in reviews if r['repo']=='ecosystem'],'files':report_files,'authority':'PRIVATE_REVIEW_ONLY_NO_GLOBAL_CERTIFICATION'}
    lines=['# Supplementary quality audit','', 'Campaign: '+j['id'],'','No certification; statuses describe available evidence, not quality grades.','','| Repository | Axis | Evidence status |','|---|---|---|']
    for r in repos:
        for a in r['axes']:lines.append('| '+r['repo']+' | '+a['axis']+' | '+a['status']+' |')
    lines.extend(['','Cross-repository exact source duplicate groups: '+str(len(cross_dupes)), 'Declared cross-repository contract checks: '+str(len(summary['cross_repository_contracts'])), 'Operator reviews are declarative. A copy roundtrip is not application recovery.'])
    (out/'summary.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
    summary['human_summary_sha256']=sha((out/'summary.md').read_bytes())
    write(out/'quality.json',summary)
    print('Quality evidence:',out,flush=True)
    return summary
def export_bundle(campaign,out,baseline=None,register=None,evidence=(),quality=None):
    if quality is None:return ae.export(campaign,out,baseline,register,evidence)
    campaign=Path(campaign).resolve();q=Path(quality).resolve();out=Path(out).resolve()
    if out.suffix.lower()!='.zip' or out.exists() or any(out.is_relative_to(Path(r).resolve()) for r in [q,campaign,*([baseline] if baseline else []),*evidence]) or ae.inside_git(out):raise ValueError('Choose a new private ZIP outside evidence/Git')
    j,ch=load_campaign(campaign);raw=ae.read(ae.local(q,'quality.json'));summary=json.loads(raw)
    if summary.get('format')!=FORMAT or summary.get('campaign_id')!=j['id'] or summary.get('campaign_sha256')!=ch or summary.get('observations_sha256')!=sha(ae.read(ae.local(campaign,'observations.json'))) or not summary.get('finished_at'):
        raise ValueError('Quality evidence does not match campaign; rerun supplementary audit')
    out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='koa-quality-export-',dir=out.parent) as d:
        d=Path(d);base=d/'base.zip';final=d/'combined.zip'
        ae.export(campaign,base,baseline,register,evidence)
        with zipfile.ZipFile(base) as source,zipfile.ZipFile(final,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            m=json.loads(source.read('manifest.json'))
            files=m['files'];names={f['path'] for f in files}
            def append(n,b,kind='quality_report'):
                if n in names:raise ValueError('Duplicate archive entry')
                z.writestr(n,b);names.add(n);files.append({'path':n,'sha256':sha(b),'bytes':len(b),'kind':kind,'input_sha256':sha(b)})
            for f in list(files):
                b=source.read(f['path'])
                if sha(b)!=f['sha256']:raise ValueError('Base bundle hash mismatch')
                if f['path']=='START-HERE.md':
                    b+=b'\n## Supplementary quality audit\nRead quality/quality.json first for the supplementary coverage matrix. Each repository JSON contains measurements, limitations, scenario statuses, and operator-declared review records. Blocked and partial evidence is not success. A capture restoration is not application recovery. Review test assertions and input data before a conclusion.\n'
                    f['sha256']=sha(b);f['bytes']=len(b)
                z.writestr(f['path'],b)
            append('quality/quality.json',raw)
            human=ae.read(ae.local(q,'summary.md'))
            if sha(human)!=summary.get('human_summary_sha256'):raise ValueError('Quality summary hash mismatch')
            append('quality/summary.md',human)
            expected={f'{i:03d}-{label(r["repo"])}.json' for i,r in enumerate(j['repos'],1)}
            actual={f['path'] for f in summary['files']}
            if actual!=expected or len(summary['files'])!=len(actual):raise ValueError('Incomplete quality report index')
            for r in summary['files']:
                p=ae.local(q,r['path']);b=ae.read(p)
                if sha(b)!=r['sha256']:raise ValueError('Quality report hash mismatch')
                append('quality/'+r['path'],b)
            m['quality_format']=FORMAT;m['quality_campaign_sha256']=ch;m['file_count']=len(files)
            m['quality_axis_states']=counter(a['status'] for r in summary['repos'] for a in r['axes'])
            z.writestr('manifest.json',json.dumps(m,ensure_ascii=False,indent=2)+'\n')
        with zipfile.ZipFile(final) as z:
            if z.testzip():raise ValueError('ZIP integrity failure')
            for f in m['files']:
                if sha(z.read(f['path']))!=f['sha256']:raise ValueError('ZIP member hash mismatch')
        # Exclusive write; do not overwrite a prior AI bundle.
        try:
            with out.open('xb') as dst,final.open('rb') as src:shutil.copyfileobj(src,dst)
        except FileExistsError:raise
        except BaseException:
            out.unlink(missing_ok=True);raise
    return m
def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='cmd',required=True)
    a=s.add_parser('run');a.add_argument('--campaign',type=Path,required=True);a.add_argument('--out',type=Path,required=True);a.add_argument('--policy',type=Path);a.add_argument('--review',type=Path);a.add_argument('--approve-execution',action='store_true');a.add_argument('--python',default=sys.executable);a.add_argument('--node',default=shutil.which('node'));a.add_argument('--no-restore',action='store_true')
    a=s.add_parser('export');ae.add_arguments(a)
    args=p.parse_args(argv)
    if args.cmd=='run':
        if args.approve_execution and input('Type RUN-APPROVED after verifying all enabled commands and isolation: ')!='RUN-APPROVED':raise ValueError('Cancelled')
        run(args.campaign,args.out,args.policy,args.review,args.approve_execution,args.python,args.node,not args.no_restore)
    else:
        m=export_bundle(args.campaign,args.out,args.baseline,args.register,args.evidence_dir,args.quality_dir)
        print('Private AI ZIP:',args.out,'members:',m['file_count'])
if __name__=='__main__':
    try:main()
    except (ValueError,OSError,KeyError,TypeError) as e:sys.exit('STOP: '+str(e))
