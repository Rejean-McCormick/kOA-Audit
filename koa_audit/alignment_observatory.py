"""A9 private candidate observatory. Standalone importer; no network or public outputs."""
from __future__ import annotations
import argparse, base64, hashlib, html, json, os, re, stat, tempfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

RUN=re.compile(r'[0-9]{8}T[0-9]{6}Z-[0-9a-f]{12}\Z')
HEX=re.compile(r'[0-9a-f]{64}\Z')
RID=re.compile(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\Z')
VER=re.compile(r'[A-Za-z0-9][A-Za-z0-9.+_!-]{0,127}\Z')
STATES=('NOT_APPLICABLE','UNKNOWN','REVALIDATE','BLOCKED','MISALIGNED')
MAX=8_000_000

def keys(obj,names):
    if not isinstance(obj,dict) or set(obj)!=set(names.split()): raise ValueError('FIELD_SET_INVALID')
def match(pattern,v): return isinstance(v,str) and bool(pattern.fullmatch(v))
def need(ok):
    if not ok: raise ValueError('PROJECTION_INVALID')
def validate(d):
    keys(d,'format scope run_id as_of reference_run_id inventory_sha256 report_sha256 classification qualification coverage repositories edges')
    need(d['format']=='koa.alignment.private-observatory.v2' and d['classification']=='PRIVATE' and d['qualification']=='NOT_EVALUATED' and d['coverage']=='PARTIAL')
    need(match(HEX,d['scope']) and match(RUN,d['run_id']) and (d['reference_run_id'] is None or match(RUN,d['reference_run_id'])) and all(match(HEX,d[k]) for k in ('inventory_sha256','report_sha256')))
    need(isinstance(d['as_of'],str) and len(d['as_of'])<=40 and datetime.fromisoformat(d['as_of'].replace('Z','+00:00')).tzinfo is not None)
    need(isinstance(d['repositories'],list) and len(d['repositories'])<=1000 and isinstance(d['edges'],list) and len(d['edges'])<=20000)
    ids=set()
    for r in d['repositories']:
        keys(r,'repo_id scope versions revision tracking_revision dirty coverage status changed impact candidate')
        need(match(RID,r['repo_id']) and len(r['repo_id'])<=200 and r['repo_id'] not in ids and r['scope'] in ('C0','COMPANION'))
        ids.add(r['repo_id']); need(r['status'] in STATES and r['dirty'] in ('CLEAN','DIRTY','UNKNOWN') and r['coverage'] in ('COMPLETE','PARTIAL','UNKNOWN','MISSING'))
        need(all(type(r[k]) is bool for k in ('changed','impact','candidate')) and isinstance(r['versions'],list) and len(r['versions'])<=1000)
        need(all(match(VER,v) for v in r['versions']) and r['versions']==sorted(set(r['versions'])))
        need(all(r[k] is None or match(re.compile(r'(?:[0-9a-f]{40}|[0-9a-f]{64})\Z'),r[k]) for k in ('revision','tracking_revision')))
    edges=set()
    for e in d['edges']:
        keys(e,'consumer provider status count')
        need(e['consumer'] in ids and e['provider'] in ids and e['status'] in STATES and type(e['count']) is int and 0<e['count']<=100000)
        token=(e['consumer'],e['provider'],e['status']); need(token not in edges); edges.add(token)
    return d

def safe(path):
    p=Path(path).absolute()
    for q in (p,*p.parents):
        try: s=q.lstat()
        except FileNotFoundError: continue
        if stat.S_ISLNK(s.st_mode) or getattr(s,'st_file_attributes',0)&0x400: raise ValueError('LINK_REFUSED')
    return p

def read(path):
    p=safe(path); need(stat.S_ISREG(p.stat().st_mode))
    with p.open('rb') as f: b=f.read(MAX+1)
    need(len(b)<=MAX)
    def unique(pairs):
        d={}
        for k,v in pairs:
            if k in d: raise ValueError('DUPLICATE_KEY')
            d[k]=v
        return d
    return json.loads(b,object_pairs_hook=unique)

def canonical(d): return (json.dumps(d,sort_keys=True,ensure_ascii=True,indent=2)+'\n').encode()
def digest(d): return hashlib.sha256(canonical(d)).hexdigest()
def base():
    p=safe(Path(os.environ.get('LOCALAPPDATA') or Path.home()/'.local/share')/'kOA-GitHub-Audit'/'alignment-observatory')
    if p.resolve().is_relative_to(Path(__file__).resolve().parents[1]): raise ValueError('PRIVATE_STORAGE_INSIDE_REPOSITORY')
    return p

def atomic(path,raw,exclusive=False):
    path=safe(path); path.parent.mkdir(parents=True,exist_ok=True)
    fd,n=tempfile.mkstemp(prefix='.a9-',dir=path.parent)
    try:
        with os.fdopen(fd,'wb') as f: f.write(raw); f.flush(); os.fsync(f.fileno())
        if exclusive: os.link(n,path)
        else: os.replace(n,path)
    finally: Path(n).unlink(missing_ok=True)

def load_record(p):
    r=read(p); keys(r,'imported_at sha256 data'); d=validate(r['data']); need(r['sha256']==digest(d) and p.stem==d['run_id'] and p.parent.name==d['scope']); need(isinstance(r['imported_at'],str) and datetime.fromisoformat(r['imported_at']).tzinfo is not None); return r

def records(scope):
    need(match(HEX,scope)); folder=safe(base()/'records'/scope)
    if not folder.exists(): return []
    return sorted((load_record(p) for p in folder.glob('*.json') if match(RUN,p.stem)),key=lambda r:(datetime.fromisoformat(r['data']['as_of'].replace('Z','+00:00')),r['data']['run_id']),reverse=True)

LABEL={'UNKNOWN':'Inconnu','REVALIDATE':'À revalider','BLOCKED':'Bloqué','MISALIGNED':'À aligner','NOT_APPLICABLE':'Sans objet'}
CSS='body{font:15px system-ui;margin:24px;color:#173238;background:#f4f7f7}h1,h2{color:#103c3d}table{border-collapse:collapse;background:white;margin:12px 0}td,th{padding:6px 9px;border:1px solid #d2dcdc;text-align:left}th{background:#e0eaea} .UNKNOWN{background:#e5e7eb}.REVALIDATE{background:#fde6ad}.BLOCKED{background:#e8d6fa}.MISALIGNED{background:#f7cccc}.NOT_APPLICABLE{background:#f3f4f6}.scroll{overflow:auto;max-height:640px}.matrix td{text-align:center;min-width:24px}.matrix th{font-size:11px}.flag{color:#175ba0}small{color:#486269}a{color:#145f75} details{margin:12px 0}'
CSS += '.scroll thead th,.matrix tr:first-child th{position:sticky;top:0;z-index:2}.matrix tr th:first-child{position:sticky;left:0;z-index:1;white-space:nowrap}.matrix tr:first-child th:first-child{z-index:3} .tools{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin:12px 0} input,select,button{font:inherit;padding:5px} [hidden]{display:none!important} .tiles{display:flex;gap:12px;flex-wrap:wrap}.tiles span{background:white;border:1px solid #d2dcdc;padding:10px} .relations{max-height:420px;overflow:auto} .mono{font-family:monospace} .history{max-height:480px;overflow:auto} .matrix .dim{opacity:.28} .graph{display:grid;grid-template-columns:1fr minmax(110px,0.7fr) 1fr;gap:12px;align-items:center;background:white;padding:12px;border:1px solid #d2dcdc} .graph div{min-width:0;overflow-wrap:anywhere} .graph p{padding:6px;margin:4px;background:#f0f4f4} .graph h3{font-size:14px;margin:0 0 6px} .graph-center{text-align:center;font-weight:bold} .graph-center p{background:#e0eaea}'
SCRIPT = r"""(()=>{
const q=document.getElementById('query'), state=document.getElementById('state'), focus=document.getElementById('focus'), pause=document.getElementById('pause');
if(!q)return;
const items=[...document.querySelectorAll('[data-repo]')], rels=[...document.querySelectorAll('[data-consumer]')];
const apply=()=>{const v=q.value.trim().toLowerCase(), s=state.value, f=focus.value; let n=0;
for(const r of items){const ok=(!v||r.textContent.toLowerCase().includes(v))&&(!s||r.dataset.status===s)&&(!f||r.dataset.repo===f);r.hidden=!ok;if(ok)n++;}
for(const r of rels){r.hidden=!!((v&&!r.textContent.toLowerCase().includes(v))||(s&&r.dataset.status!==s)||(f&&r.dataset.consumer!==f&&r.dataset.provider!==f));}
document.getElementById('visible').textContent=n+' dépôt(s) affiché(s)';
const selected=new Set(items.filter(r=>!r.hidden).map(r=>r.dataset.repo));
const neighborhood=new Set(selected);if(f||v||s)for(const r of rels){if(selected.has(r.dataset.consumer)||selected.has(r.dataset.provider)){neighborhood.add(r.dataset.consumer);neighborhood.add(r.dataset.provider);}}
for(const r of document.querySelectorAll('[data-matrix-row]'))r.hidden=!neighborhood.has(r.dataset.matrixRow);
for(const c of document.querySelectorAll('[data-matrix-col]'))c.hidden=!neighborhood.has(c.dataset.matrixCol);
for(const c of document.querySelectorAll('[data-edge-states]'))c.classList.toggle('dim',!!s&&!c.dataset.edgeStates.split(' ').includes(s));
const inc=document.getElementById('incoming'),out=document.getElementById('outgoing'),center=document.getElementById('graph-focus');inc.replaceChildren();out.replaceChildren();center.textContent=f||'Choisir un dépôt dans le focus';
const add=(parent,label)=>{const p=document.createElement('p');p.textContent=label;parent.append(p);};
if(f){for(const r of rels){if(r.hidden)continue;const label=r.cells[2].textContent+' · '+r.cells[3].textContent;if(r.dataset.provider===f)add(inc,r.dataset.consumer+' → ('+label+')');if(r.dataset.consumer===f)add(out,'→ '+r.dataset.provider+' ('+label+')');}if(!inc.children.length)add(inc,'Aucun arc affiché');if(!out.children.length)add(out,'Aucun arc affiché');}
};
for(const el of [q,state,focus])el.addEventListener('input',apply);apply();
const before=document.getElementById('before'),after=document.getElementById('after'),out=document.getElementById('compare-result');
const compare=()=>{out.replaceChildren();const a=document.getElementById(before.value),b=document.getElementById(after.value);if(!a||!b)return;
const map=t=>new Map([...t.querySelectorAll('tbody tr')].map(r=>[r.cells[0].textContent,[...r.cells].slice(1).map(c=>c.textContent)]));const x=map(a),y=map(b);let n=0;
for(const k of [...new Set([...x.keys(),...y.keys()])].sort()){const u=x.get(k),v=y.get(k);if(JSON.stringify(u)===JSON.stringify(v))continue;const tr=document.createElement('tr');for(const val of [k,u?u.join(' · '):'Absent',v?v.join(' · '):'Absent']){const td=document.createElement('td');td.textContent=val;tr.append(td);}out.append(tr);n++;}
document.getElementById('compare-count').textContent=n+' différence(s) dans les valeurs affichées (version, révision, statut, indicateurs).';};
before.addEventListener('change',compare);after.addEventListener('change',compare);compare();
setInterval(()=>{if(!pause.checked&&!q.value&&!state.value&&!focus.value&&before.selectedIndex===Math.min(1,before.options.length-1)&&after.selectedIndex===0&&!document.querySelector('details[open]'))location.reload();},30000);
})();"""
SCRIPT_HASH=base64.b64encode(hashlib.sha256(SCRIPT.encode()).digest()).decode()
def esc(v): return html.escape(str(v),quote=True)
def page(title,body,interactive=False):
    refresh='' if interactive else '<meta http-equiv="refresh" content="30">'
    csp="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'; script-src 'sha256-"+SCRIPT_HASH+"'"
    return ('<!doctype html><html lang="fr"><meta charset="utf-8">'+refresh+'<meta http-equiv="Content-Security-Policy" content="'+esc(csp)+'"><title>'+esc(title)+'</title><style>'+CSS+'</style><h1>'+esc(title)+'</h1><p>Privé, local · Couverture partielle · Aucune qualification · Actualisation toutes les 30 s (hors consultation filtrée)</p>'+body+('<script>'+SCRIPT+'</script>' if interactive else '')+'</html>').encode('utf-8')
def table(headers,rows): return '<table><thead><tr>'+''.join('<th>'+esc(h)+'</th>' for h in headers)+'</tr></thead><tbody>'+''.join(rows)+'</tbody></table>'
def tr(vals): return '<tr>'+''.join('<td>'+esc(v)+'</td>' for v in vals)+'</tr>'
def render_scope(scope):
    rs=records(scope)
    if not rs: return
    latest=rs[0]; d=latest['data']; rows=d['repositories']; ids=[r['repo_id'] for r in rows]; counts=Counter(r['status'] for r in rows)
    ref=next((r['data'] for r in rs if r['data']['run_id']==d['reference_run_id']),None); old={r['repo_id']:r['versions'] for r in ref['repositories']} if ref else {}
    body='<p><a href="../index.html">Toutes les racines</a></p><p>Observation : '+esc(d['as_of'])+' · Import : '+esc(latest['imported_at'])+' · Référence : '+esc(d['reference_run_id'] or 'aucune')+'</p><p>'+esc(len(rows))+' dépôts · '+esc(' · '.join(LABEL[k]+' : '+str(counts[k]) for k in STATES))+'</p>'
    body+='<div class="tiles">'+''.join('<span>'+esc(label)+': <strong>'+str(value)+'</strong></span>' for label,value in [('Versions recensées',sum(bool(r['versions']) for r in rows)),('Sans version recensée',sum(not r['versions'] for r in rows)),('Modifiés',sum(r['changed'] for r in rows)),('Impacts potentiels',sum(r['impact'] for r in rows)),('Paires de dépendances',len({(e['consumer'],e['provider']) for e in d['edges']}))])+'</div>'
    body+='<div class="tools"><label>Recherche <input id="query" type="search"></label><label>Statut <select id="state"><option value="">Tous</option>'+''.join('<option value="'+k+'">'+esc(LABEL[k])+'</option>' for k in STATES)+'</select></label><label>Focus dépôt <select id="focus"><option value="">Tous</option>'+''.join('<option value="'+esc(r)+'">'+esc(r)+'</option>' for r in ids)+'</select></label><label><input id="pause" type="checkbox"> Suspendre actualisation</label><span id="visible"></span></div><p>La matrice filtre les dépôts correspondants et leurs voisins; les statuts non sélectionnés sont atténués. Les tirets restent des relations non recensées.</p>'
    body+='<h2>Versions et alignement</h2><div class="scroll">'+table(['Dépôt','Périmètre','Versions de référence','Versions locales déclarées','Révision locale','Suivi Git en cache','État local','Alignement','Évolution / impact'],['<tr data-repo="'+esc(r['repo_id'])+'" data-status="'+r['status']+'"><td>'+esc(r['repo_id'])+'</td><td>'+esc(r['scope'])+'</td><td>'+esc(', '.join(old.get(r['repo_id'],[])) or '—')+'</td><td>'+esc(', '.join(r['versions']) or '—')+'</td><td>'+esc(r['revision'] or '—')+'</td><td>'+esc(r['tracking_revision'] or '—')+'</td><td>'+esc(r['dirty']+' / '+r['coverage'])+'</td><td class="'+r['status']+'">'+esc(LABEL[r['status']])+'</td><td class="flag">'+esc(' · '.join(k for k,v in [('Modifié',r['changed']),('Impact potentiel',r['impact']),('Écart candidat',r['candidate'])] if v) or '—')+'</td></tr>' for r in rows])+'</div>'
    cells={}
    for e in d['edges']: cells.setdefault((e['consumer'],e['provider']),[]).append(e)
    body+='<h2>Matrice (ligne consommateur → colonne fournisseur)</h2><p>— : aucune dépendance recensée, pas une preuve d’absence. Les chiffres indiquent les relations observées.</p>'
    if len(ids)<=150:
        body+='<div class="scroll"><table class="matrix"><tr><th>Cons. / Four.</th>'+''.join('<th data-matrix-col="'+esc(r)+'" title="'+esc(r)+'">'+str(i+1)+'</th>' for i,r in enumerate(ids))+'</tr>'
        for i,c in enumerate(ids):
            body+='<tr data-matrix-row="'+esc(c)+'"><th>'+str(i+1)+' '+esc(c)+'</th>'
            for p in ids:
                es=cells.get((c,p),[]); worst=max((e['status'] for e in es),key=STATES.index,default=''); body+='<td data-matrix-col="'+esc(p)+'" data-edge-states="'+esc(' '.join(e['status'] for e in es))+'" class="'+worst+'" title="'+esc(' · '.join(LABEL[e['status']]+': '+str(e['count']) for e in es))+'">'+(str(sum(e['count'] for e in es)) if es else '—')+'</td>'
            body+='</tr>'
        body+='</table></div>'
    else: body+='<p>Matrice limitée à 150 dépôts; utiliser la liste des relations.</p>'
    body+='<h2>Graphe local — focus</h2><div class="graph"><div><h3>Consommateurs (entrants)</h3><div id="incoming"></div></div><div class="graph-center"><p id="graph-focus">Choisir un dépôt</p></div><div><h3>Fournisseurs (sortants)</h3><div id="outgoing"></div></div></div><h2>Relations détaillées</h2><p>Arcs du graphe : consommateur → fournisseur. Déclarations agrégées, pas des preuves. Utiliser le focus pour les relations entrantes et sortantes.</p><div class="relations">'+table(['Consommateur','Fournisseur','Statut','Nombre'],['<tr data-consumer="'+esc(e['consumer'])+'" data-provider="'+esc(e['provider'])+'" data-status="'+e['status']+'"><td>'+esc(e['consumer'])+'</td><td>'+esc(e['provider'])+'</td><td class="'+e['status']+'">'+esc(LABEL[e['status']])+'</td><td>'+str(e['count'])+'</td></tr>' for e in d['edges']])+'</div>'
    if not d['edges']: body+='<p>Aucune relation recensée dans cette observation.</p>'
    recent=rs[:20]
    body+='<h2>Comparer deux observations</h2><div class="tools">'
    for key,label,index in [('before','Avant',min(1,len(recent)-1)),('after','Après',0)]:
        body+='<label>'+label+' <select id="'+key+'">'+''.join('<option value="hist-'+str(i)+'"'+(' selected' if i==index else '')+'>'+esc(r['data']['as_of'])+'</option>' for i,r in enumerate(recent))+'</select></label>'
    body+='</div><p id="compare-count"></p><table><thead><tr><th>Dépôt</th><th>Avant</th><th>Après</th></tr></thead><tbody id="compare-result"></tbody></table><h2>Historique (20 dernières observations)</h2>'
    for i,r in enumerate(recent):
        x=r['data']; body+='<details><summary>'+esc(x['run_id']+' · '+x['as_of'])+'</summary><div class="history" id="hist-'+str(i)+'">'+table(['Dépôt','Versions','Révision','Statut','Modifié','Impact'],[tr([v['repo_id'],', '.join(v['versions']) or '—',v['revision'] or '—',LABEL[v['status']],v['changed'],v['impact']]) for v in x['repositories']])+'</div></details>'
    atomic(base()/'views'/(scope+'.html'),page('kOA — Observatoire des versions',body,interactive=True))

def dashboard():
    b=base(); folder=safe(b/'records'); links=[]
    if folder.exists():
        for p in sorted(folder.iterdir()):
            if not match(HEX,p.name): continue
            rs=records(p.name)
            if rs:
                render_scope(p.name); links.append('<li><a href="views/'+p.name+'.html">Racine '+p.name[:12]+'</a> · '+esc(len(rs))+' observations · '+esc(rs[0]['data']['as_of'])+'</li>')
    contract_folder=safe(b/'contract-records')
    if contract_folder.exists():
        for p in sorted(contract_folder.iterdir()):
            if match(HEX,p.name) and contract_render(p.name):links.append('<li><a href="contract-views/'+p.name+'.html">Catalogue contractuel C0 (A11) — '+p.name[:12]+'</a></li>')
    discovery_folder=safe(b/'discovery-records')
    if discovery_folder.exists():
        for p in sorted(discovery_folder.iterdir()):
            if match(HEX,p.name) and discovery_render(p.name):links.append('<li><a href="discovery-views/'+p.name+'.html">Découverte contractuelle C0 (A12) — '+p.name[:12]+'</a></li>')
    qfolder=safe(b/'qualification-records')
    if qfolder.exists():
        for p in sorted(qfolder.iterdir()):
            if match(HEX,p.name) and qualification_render(p.name):links.append('<li><a href="qualification-views/'+p.name+'.html">Qualification readiness (A18) — '+p.name[:12]+'</a></li>')
    target=b/'index.html'; atomic(target,page('kOA — Observatoire privé','<ul>'+''.join(links)+'</ul>' if links else '<p>Aucune observation importée. Activer le pont A9 dans kOA-Diag puis observer.</p>')); return target

def import_projection(path):
    d=validate(read(path)); target=base()/'records'/d['scope']/(d['run_id']+'.json'); h=digest(d); record={'imported_at':datetime.now(timezone.utc).isoformat(),'sha256':h,'data':d}
    try: atomic(target,canonical(record),True); state='IMPORTED'
    except FileExistsError:
        if load_record(target)['sha256']!=h: raise ValueError('RUN_ID_CONFLICT')
        state='ALREADY_IMPORTED'
    dashboard(); return {'state':state,'run_id':d['run_id'],'sha256':h}

# A11 is deliberately a separate dataset and never rewrites v2 observations.
CONTRACT_ID=re.compile(r'[A-Za-z0-9][A-Za-z0-9_.:/-]{0,249}\Z')
CONTRACT_FAMILIES={'INTERNAL_INTERACTION','EXTERNAL_INTEGRATION','UPSTREAM_PIN','GOVERNANCE_REFERENCE','DOMAIN_SEMANTIC','PLATFORM'}
CONTRACT_STATES={'INDEXED','NOT_IN_ACTIVE_INDEX','OBSERVED','LOCAL_DRAFT_OR_PROTOTYPE','DOCUMENTARY_REFERENCE'}

def contract_path(v):
    return match(CONTRACT_ID,v) and ':' not in v and all(p not in ('','.','..') for p in v.split('/'))

def contract_file(f,copy=False):
    keys(f,'repo path expected_sha256 actual_sha256 status'+(' of_path pin_manifest pin_sha256 copy_status' if copy else ''))
    need(match(RID,f['repo']) and contract_path(f['path']) and match(HEX,f['expected_sha256']) and (f['actual_sha256'] is None or match(HEX,f['actual_sha256'])))
    expected='UNAVAILABLE' if f['actual_sha256'] is None else 'BYTES_MATCH_BASELINE' if f['actual_sha256']==f['expected_sha256'] else 'BYTES_CHANGED'
    need(f['status']==expected)
    if copy:
        need(contract_path(f['of_path']) and (f['pin_manifest'] is None or contract_path(f['pin_manifest'])) and (f['pin_sha256'] is None or match(HEX,f['pin_sha256'])))
        need(f['pin_manifest'] is not None or f['pin_sha256'] is None)

def validate_contracts(d):
    keys(d,'format classification coverage qualification scope run_id as_of linked_inventory_run catalog_sha256 contracts references historical_flows')
    need(d['format']=='koa.contract-observation.v1' and d['classification']=='PRIVATE' and d['coverage']=='PARTIAL' and d['qualification']=='NOT_EVALUATED')
    need(match(HEX,d['scope']) and match(RUN,d['run_id']) and match(HEX,d['catalog_sha256']) and (d['linked_inventory_run'] is None or match(RUN,d['linked_inventory_run'])))
    need(isinstance(d['as_of'],str) and len(d['as_of'])<=40 and datetime.fromisoformat(d['as_of']).tzinfo is not None)
    need(isinstance(d['contracts'],list) and 0<len(d['contracts'])<=2000 and isinstance(d['references'],list) and len(d['references'])<=200)
    ids=set(); physical=set()
    for c in d['contracts']:
        keys(c,'id owner family version state declared_sources declared_targets files copies')
        need(match(CONTRACT_ID,c['id']) and c['id'] not in ids and match(RID,c['owner']) and c['family'] in CONTRACT_FAMILIES and c['state'] in CONTRACT_STATES and (c['version'] is None or match(CONTRACT_ID,c['version'])))
        ids.add(c['id'])
        for k in ('declared_sources','declared_targets'):need(isinstance(c[k],list) and len(c[k])<=100 and all(match(CONTRACT_ID,v) for v in c[k]))
        need(isinstance(c['files'],list) and 0<len(c['files'])<=100 and isinstance(c['copies'],list) and len(c['copies'])<=200)
        own={}
        for f in c['files']:
            contract_file(f);key=(f['repo'],f['path'].casefold());need(f['repo']==c['owner'] and key not in physical);physical.add(key);own[f['path']]=f
        for f in c['copies']:
            contract_file(f,True);key=(f['repo'],f['path'].casefold());need(key not in physical and f['of_path'] in own);physical.add(key);owner=own[f['of_path']];need(f['expected_sha256']==owner['expected_sha256'])
            a,b,p=f['actual_sha256'],owner['actual_sha256'],f['pin_sha256']
            state='UNAVAILABLE' if not a or not b or (f['pin_manifest'] and not p) else 'PIN_DIFFERS' if p and (p!=a or p!=b) else 'COPY_DIFFERS' if a!=b else 'COPY_MATCHES_OWNER'
            need(state==f['copy_status'])
    for f in d['references']:contract_file(f)
    need(isinstance(d['historical_flows'],list) and len(d['historical_flows'])<=10000)
    flow_ids=set()
    for f in d['historical_flows']:
        keys(f,'boundary_key source target review required source_sha256')
        need(match(re.compile(r'[a-f0-9]{20}\Z'),f['boundary_key']) and f['boundary_key'] not in flow_ids and match(HEX,f['source_sha256']))
        flow_ids.add(f['boundary_key'])
        need(all(f[k] is None or match(RID,f[k]) for k in ('source','target')) and f['review'] in ('APPROVED','UNREVIEWED','REJECTED','DEFERRED') and (f['required'] is None or type(f['required']) is bool) and (f['review']=='APPROVED' or f['required'] is None))
    return d

def contract_records(scope):
    need(match(HEX,scope));folder=safe(base()/'contract-records'/scope)
    if not folder.exists():return []
    rows=[]
    for p in folder.glob('*.json'):
        if not match(RUN,p.stem):continue
        r=read(p);keys(r,'imported_at sha256 data');d=validate_contracts(r['data']);need(r['sha256']==digest(d) and p.stem==d['run_id'] and d['scope']==scope);need(datetime.fromisoformat(r['imported_at']).tzinfo is not None);rows.append(r)
    return sorted(rows,key=lambda r:(datetime.fromisoformat(r['data']['as_of']),r['data']['run_id']),reverse=True)

def contract_render(scope):
    history=contract_records(scope)
    if not history:return None
    d=history[0]['data']; cs=d['contracts']; copies=Counter(f['copy_status'] for c in cs for f in c['copies']); files=Counter(f['status'] for c in cs for f in c['files']); families=Counter(c['family'] for c in cs)
    body='<p><a href="../index.html">Retour aux observations</a></p><p>Privé, local · Couverture partielle · Aucune qualification · Références de catalogue, pas de validation métier.</p>'
    body+='<p>Observation contractuelle : '+esc(d['as_of'])+' · Contexte inventaire : '+esc(d['linked_inventory_run'] or '—')+' · '+str(len(cs))+' entrées</p>'
    body+=table(['Famille','Entrées'],[tr([fr(k)+' ('+k+')',v]) for k,v in sorted(families.items())])+table(['Constat sur les octets','Fichiers'],[tr([fr(k)+' ('+k+')',v]) for k,v in sorted(files.items())])+table(['Constat sur les copies','Copies'],[tr([fr(k)+' ('+k+')',v]) for k,v in sorted(copies.items())])
    for family in sorted(families):
        body+='<h2>'+esc(family)+'</h2>'
        for c in (r for r in cs if r['family']==family):
            body+='<details><summary>'+esc(c['id']+' · '+c['state']+' · '+str(len(c['copies']))+' copie(s)')+'</summary><p>Autorité / dépôt de référence : '+esc(c['owner'])+' · Version : '+esc(c['version'] or 'Non déclarée')+'</p>'
            body+='<p>Systèmes déclarés (sens du flux, pas de dépendance déduite) : '+esc(', '.join(c['declared_sources']) or '—')+' → '+esc(', '.join(c['declared_targets']) or '—')+'</p>'
            body+=table(['Référence','État des octets','SHA actuel'],[tr([f['path'],f['status'],f['actual_sha256'] or '—']) for f in c['files']])
            if c['copies']:body+=table(['Copie','Artefact canonique','Constat','SHA actuel'],[tr([f['repo']+':'+f['path'],f['of_path'],f['copy_status'],f['actual_sha256'] or '—']) for f in c['copies']])
            body+='</details>'
    body+='<h2>Références C0 et catalogues propriétaires</h2>'+table(['Dépôt','Référence','État'],[tr([f['repo'],f['path'],f['status']]) for f in d['references']])
    flows=d['historical_flows']; counts=Counter(f['review'] for f in flows)
    body+='<h2>Flux historiques — distincts des dépendances</h2><p>Décisions historiques, non requalifiées. Les identités non résolues restent inconnues.</p>'+table(['Revue historique','Nombre'],[tr([k,v]) for k,v in sorted(counts.items())])
    body+=table(['Source','Destination','Revue historique','Obligatoire','Identifiant'],[tr([f['source'] or 'Non résolue',f['target'] or 'Non résolue',f['review'],f['required'],f['boundary_key']]) for f in flows])
    body+='<h2>Historique contractuel (20 dernières observations)</h2>'+table(['Observation','Contexte inventaire','Fichiers modifiés','Copies à revoir'],[tr([r['data']['as_of'],r['data']['linked_inventory_run'] or '—',sum(f['status']!='BYTES_MATCH_BASELINE' for c in r['data']['contracts'] for f in c['files']),sum(f['copy_status']!='COPY_MATCHES_OWNER' for c in r['data']['contracts'] for f in c['copies'])]) for r in history[:20]])
    target=base()/'contract-views'/(scope+'.html');atomic(target,page('kOA — Catalogue contractuel C0',body));return target

def import_contracts(path):
    d=validate_contracts(read(path));target=base()/'contract-records'/d['scope']/(d['run_id']+'.json');h=digest(d);record={'imported_at':datetime.now(timezone.utc).isoformat(),'sha256':h,'data':d}
    try:atomic(target,canonical(record),True);state='IMPORTED'
    except FileExistsError:
        old=next((r for r in contract_records(d['scope']) if r['data']['run_id']==d['run_id']),None)
        if not old or old['sha256']!=h:raise ValueError('CONTRACT_RUN_ID_CONFLICT')
        state='ALREADY_IMPORTED'
    dashboard();return {'state':state,'run_id':d['run_id'],'sha256':h}


# A12: independent discovery records; never mutate the A11 baseline or qualification.
DISCOVERY_KINDS={'OWNER_CATALOG','JSON_SCHEMA','API_DESCRIPTOR','INTERACTION_PROFILE','WIRE_DESCRIPTOR','CONTRACT_MANIFEST'}
DISCOVERY_GAPS={'REPOSITORY_UNAVAILABLE','FILE_UNAVAILABLE_OR_UNSUPPORTED_PATH','DIRECTORY_LIMIT','CANDIDATE_LIMIT','ENTRY_LIMIT','LINK_SKIPPED','DEPTH_LIMIT','DIRECTORY_UNAVAILABLE','GLOBAL_LIMIT','NESTED_REPOSITORY_SKIPPED'}
OFFER_STATES={'NEW_REVIEW','CHANGE_REVIEW','UNCHANGED','CONFLICT','BYTES_UNVERIFIED','INVALID_EXPORT','REMOVAL_REVIEW','AUTHORITY_REVIEW'}

def validate_discovery(d):
    keys(d,'format classification coverage qualification scope run_id as_of linked_inventory_run catalog_sha256 policy_sha256 repositories candidates offers matrix historical_review')
    need(d['format']=='koa.contract-discovery.v1' and d['classification']=='PRIVATE' and d['coverage']=='PARTIAL' and d['qualification']=='NOT_EVALUATED')
    need(match(HEX,d['scope']) and match(HEX,d['catalog_sha256']) and match(RUN,d['run_id']) and (d['linked_inventory_run'] is None or match(RUN,d['linked_inventory_run'])))
    need(isinstance(d['as_of'],str) and len(d['as_of'])<=40 and datetime.fromisoformat(d['as_of']).tzinfo is not None)
    need(d['policy_sha256'] is None or match(HEX,d['policy_sha256']))
    for k,n in [('repositories',1000),('candidates',4000),('offers',10000),('matrix',20000),('historical_review',10000)]:need(isinstance(d[k],list) and len(d[k])<=n)
    ids=set();counts=Counter()
    def repo(v):return match(RID,v) and len(v)<=200 and v in ids
    def tok(v):return match(CONTRACT_ID,v)
    def version(v):return v is None or tok(v)
    for r in d['repositories']:
        keys(r,'repo candidates gaps');need(match(RID,r['repo']) and len(r['repo'])<=200 and r['repo'] not in ids and type(r['candidates']) is int and 0<=r['candidates']<=100 and isinstance(r['gaps'],list) and len(r['gaps'])<=len(DISCOVERY_GAPS) and all(g in DISCOVERY_GAPS for g in r['gaps']) and len(set(r['gaps']))==len(r['gaps']));ids.add(r['repo'])
    seen=set()
    for f in d['candidates']:
        keys(f,'repo path kind sha256 version');need(repo(f['repo']) and contract_path(f['path']) and f['kind'] in DISCOVERY_KINDS and match(HEX,f['sha256']) and version(f['version']));k=(f['repo'],f['path'].casefold());need(k not in seen);seen.add(k);counts[f['repo']]+=1
    need(all(counts[r['repo']]==r['candidates'] for r in d['repositories']))
    seen=set()
    for o in d['offers']:
        keys(o,'repo path sha256 id version status');need(repo(o['repo']) and contract_path(o['path']) and (o['sha256'] is None or match(HEX,o['sha256'])) and (o['id'] is None or tok(o['id'])) and version(o['version']) and o['status'] in OFFER_STATES)
        need((o['status']=='INVALID_EXPORT')==(o['id'] is None) and (o['sha256'] is not None or o['status']=='INVALID_EXPORT'));k=(o['repo'],o['path'],o['id']);need(k not in seen);seen.add(k)
    seen=set();contracts=set();meta={}
    for r in d['matrix']:
        keys(r,'contract family version state role repo label endpoint_kind status');need(tok(r['contract']) and r['family'] in CONTRACT_FAMILIES and version(r['version']) and r['state'] in CONTRACT_STATES and r['role'] in ('OWNER','SOURCE','TARGET','COPY') and (r['repo'] is None or repo(r['repo'])) and tok(r['label']) and r['status'] in ('REVIEW_REQUIRED','STATIC_MATCH_ONLY'))
        need((r['endpoint_kind']=='REGISTERED_REPO')==(r['repo'] is not None) and r['endpoint_kind'] in ('REGISTERED_REPO','LOGICAL_PARTICIPANT','UNRESOLVED'));need(r['role'] not in ('OWNER','COPY') or (r['repo'] is not None and r['repo']==r['label']));k=(r['contract'],r['role'],r['repo'],r['label']);need(k not in seen);seen.add(k);contracts.add(r['contract']);m=tuple(r[x] for x in ('family','version','state','status'));need(meta.setdefault(r['contract'],m)==m)
    seen=set()
    for f in d['historical_review']:
        keys(f,'id review required source_sha256 source target source_kind target_kind source_candidate target_candidate source_logical target_logical match_kind profile_candidates');need(match(re.compile(r'[a-f0-9]{20}\Z'),f['id']) and f['id'] not in seen and f['review'] in ('APPROVED','DEFERRED','REJECTED','UNREVIEWED') and match(HEX,f['source_sha256']));seen.add(f['id'])
        need((f['required'] is None or type(f['required']) is bool) and (f['review']=='APPROVED' or f['required'] is None))
        for k in ('source','target'):
            kind=f[k+'_kind'];v=f[k];candidate=f[k+'_candidate'];logical=f[k+'_logical']
            need((kind=='REGISTERED_REPO' and repo(v) and candidate is None and logical is None) or (kind=='REPO_CANDIDATE' and v is None and repo(candidate) and logical is None) or (kind=='LOGICAL_PARTICIPANT' and v is None and candidate is None and tok(logical)) or (kind in ('UNRESOLVED','REJECTED_UNRESOLVED') and v is None and candidate is None and logical is None))
            need(kind!='REJECTED_UNRESOLVED' or f['review']=='REJECTED')
        need(isinstance(f['profile_candidates'],list) and len(f['profile_candidates'])<=2000 and all(tok(x) and x in contracts and meta[x][2]=='INDEXED' for x in f['profile_candidates']) and len(set(f['profile_candidates']))==len(f['profile_candidates']))
        need(f['match_kind'] in ('NONE','ENDPOINTS_ONLY','EXACT_PROFILE_AND_ENDPOINTS') and (f['match_kind']=='NONE')==(not f['profile_candidates']) and (f['review']!='REJECTED' or f['match_kind']=='NONE'))
    return d

FR_DISCOVERY={'NEW_REVIEW':'Nouveau — à revoir','CHANGE_REVIEW':'Modification — à revoir','UNCHANGED':'Déclaration inchangée','CONFLICT':'Conflit de référence','BYTES_UNVERIFIED':'Octets non vérifiés','INVALID_EXPORT':'Catalogue invalide','REMOVAL_REVIEW':'Retrait à revoir','AUTHORITY_REVIEW':'Autorité à revoir','EXACT_PROFILE_AND_ENDPOINTS':'Profil et participants concordants','ENDPOINTS_ONLY':'Participants concordants seulement','NONE':'Aucune suggestion','STATIC_MATCH_ONLY':'Concordance statique uniquement','REVIEW_REQUIRED':'À revoir','INTERNAL_INTERACTION':'Interactions internes IK','EXTERNAL_INTEGRATION':'Intégration externe Daat','GOVERNANCE_REFERENCE':'Références de gouvernance','UPSTREAM_PIN':'Verrous amont','DOMAIN_SEMANTIC':'Contrats métier','PLATFORM':'Plateforme','OWNER':'Propriétaire déclaré','SOURCE':'Source déclarée','TARGET':'Destination déclarée','COPY':'Copie','UNREVIEWED':'Non révisé','APPROVED':'Approuvé historiquement','DEFERRED':'Différé','REJECTED':'Rejeté historiquement','BYTES_MATCH_BASELINE':'Octets identiques','BYTES_CHANGED':'Octets modifiés','UNAVAILABLE':'Indisponible','COPY_MATCHES_OWNER':'Copie identique','PIN_DIFFERS':'Verrou divergent','COPY_DIFFERS':'Copie divergente'}
def fr(v):return FR_DISCOVERY.get(v,v)

def discovery_records(scope):
    need(match(HEX,scope));folder=safe(base()/'discovery-records'/scope)
    if not folder.exists():return []
    rows=[]
    for p in folder.glob('*.json'):
        if not match(RUN,p.stem):continue
        r=read(p);keys(r,'imported_at sha256 data');d=validate_discovery(r['data']);need(r['sha256']==digest(d) and p.stem==d['run_id'] and d['scope']==scope and datetime.fromisoformat(r['imported_at']).tzinfo is not None);rows.append(r)
    return sorted(rows,key=lambda r:(datetime.fromisoformat(r['data']['as_of']),r['data']['run_id']),reverse=True)

def endpoint_display(f,k):
    return f[k] or ('Candidat : '+f[k+'_candidate'] if f[k+'_candidate'] else 'Participant logique : '+f[k+'_logical'] if f[k+'_logical'] else 'Non résolue (rejet historique)' if f[k+'_kind']=='REJECTED_UNRESOLVED' else 'Non résolue')

def discovery_render(scope):
    history=discovery_records(scope)
    if not history:return None
    d=history[0]['data'];counts=Counter(o['status'] for o in d['offers']);body='<p><a href="../index.html">Retour aux observations</a></p><p>Privé · Couverture partielle · Aucune qualification. Les découvertes sont des candidats, pas des contrats adoptés.</p>'
    body+='<p>'+esc(d['as_of'])+' · Inventaire '+esc(d['linked_inventory_run'] or '—')+' · '+str(len(d['repositories']))+' dépôts · '+str(len(d['candidates']))+' fichiers candidats</p>'
    body+='<h2>Propositions propriétaires</h2>'+table(['État','Nombre'],[tr([fr(k),v]) for k,v in sorted(counts.items())])+table(['Dépôt','Contrat','Version','État','Catalogue'],[tr([o['repo'],o['id'] or '—',o['version'] or 'Non déclarée',fr(o['status']),o['path']]) for o in d['offers']])
    body+='<h2>Couverture de la découverte</h2><p>Recherche bornée par noms et chemins; une absence ne signifie jamais absence de contrat.</p>'+table(['Dépôt','Candidats','Limites / lacunes'],[tr([r['repo'],r['candidates'],', '.join(r['gaps']) or 'Aucune limite rencontrée (partiel)']) for r in d['repositories']])
    body+='<h2>Fichiers candidats (non adoptés)</h2>'+table(['Dépôt','Chemin','Type','Version explicite','SHA-256'],[tr([f['repo'],f['path'],f['kind'],f['version'] or 'Non déclarée',f['sha256']]) for f in d['candidates']])
    for family in sorted({r['family'] for r in d['matrix']}):
        body+='<h2>Matrice — '+esc(fr(family))+'</h2>'+table(['Contrat','Version','État catalogue','Rôle','Composante','Constat'],[tr([r['contract'],r['version'] or '—',r['state'],fr(r['role']),r['repo'] or ('Participant logique : ' if r['endpoint_kind']=='LOGICAL_PARTICIPANT' else 'Non résolue : ')+r['label'],fr(r['status'])]) for r in d['matrix'] if r['family']==family])
    body+='<h2>Rapprochements historiques (suggestions, pas adoption)</h2>'+table(['Identifiant','Revue','Source','Destination','Rapprochement','Profils possibles'],[tr([f['id'],fr(f['review']),endpoint_display(f,'source'),endpoint_display(f,'target'),fr(f['match_kind']),', '.join(f['profile_candidates']) or '—']) for f in d['historical_review']])
    body+='<h2>Historique A12 (20 dernières observations)</h2>'+table(['Date','Candidats','Propositions à revoir'],[tr([r['data']['as_of'],len(r['data']['candidates']),sum(o['status']!='UNCHANGED' for o in r['data']['offers'])]) for r in history[:20]])
    target=base()/'discovery-views'/(scope+'.html');atomic(target,page('kOA — Découverte contractuelle A12',body));return target

def import_discovery(path):
    d=validate_discovery(read(path));target=base()/'discovery-records'/d['scope']/(d['run_id']+'.json');h=digest(d);record={'imported_at':datetime.now(timezone.utc).isoformat(),'sha256':h,'data':d}
    try:atomic(target,canonical(record),True);state='IMPORTED'
    except FileExistsError:
        old=next((r for r in discovery_records(d['scope']) if r['data']['run_id']==d['run_id']),None)
        if not old or old['sha256']!=h:raise ValueError('DISCOVERY_RUN_ID_CONFLICT')
        state='ALREADY_IMPORTED'
    dashboard();return {'state':state,'run_id':d['run_id'],'sha256':h}


# A18 readiness snapshots are observational and cannot contain a green qualification.
GATE_STATES={'NOT_REQUIRED','UNKNOWN','BLOCKED','STATIC_DRIFT','MISSING_EVIDENCE','REVIEW_REQUIRED','OWNER_FAIL','READY_FOR_E2E'}
GATE_COLORS={'NOT_REQUIRED':'#f3f4f6','UNKNOWN':'#e5e7eb','BLOCKED':'#e8d6fa','STATIC_DRIFT':'#f7cccc','MISSING_EVIDENCE':'#fde6ad','REVIEW_REQUIRED':'#fde6ad','OWNER_FAIL':'#f7cccc','READY_FOR_E2E':'#dbeafe'}
def validate_qualification(d):
    keys(d,'format classification qualification coverage scope run_id as_of repositories flows dependencies contract_states potential_impact_count')
    need(d['format']=='koa.qualification-readiness-projection.v1' and d['classification']=='PRIVATE' and d['qualification']=='NOT_EVALUATED' and d['coverage']=='PARTIAL')
    need(match(HEX,d['scope']) and match(RUN,d['run_id']) and isinstance(d['as_of'],str) and len(d['as_of'])<=40 and datetime.fromisoformat(d['as_of']).tzinfo is not None)
    need(isinstance(d['repositories'],list) and len(d['repositories'])<=1000);ids=set()
    for r in d['repositories']:
        keys(r,'repo versions revision dirty');need(match(RID,r['repo']) and len(r['repo'])<=200 and r['repo'] not in ids);ids.add(r['repo'])
        need(isinstance(r['versions'],list) and len(r['versions'])<=1000 and all(match(VER,v) for v in r['versions']) and r['versions']==sorted(set(r['versions'])))
        need(r['dirty'] in ('CLEAN','DIRTY','UNKNOWN') and (r['revision'] is None or match(re.compile(r'(?:[0-9a-f]{40}|[0-9a-f]{64})\Z'),r['revision'])))
    for key,sides in [('flows',('source','target')),('dependencies',('provider','consumer'))]:
        need(isinstance(d[key],list) and len(d[key])<=20000)
        for r in d[key]:
            keys(r,' '.join((*sides,'state')));need(r['state'] in GATE_STATES)
            need(all(r[k] in ids or (key=='flows' and r[k] is None) for k in sides))
            if r['state']=='READY_FOR_E2E':need(key=='flows' and all(r[k] in ids for k in sides))
    need(isinstance(d['contract_states'],dict) and all(k in {'UNKNOWN','BLOCKED','STATIC_DRIFT','STATIC_MATCH_ONLY'} and type(v) is int and 0<v<=2000 for k,v in d['contract_states'].items()))
    need(type(d['potential_impact_count']) is int and 0<=d['potential_impact_count']<=len(ids));return d

def qualification_records(scope):
    need(match(HEX,scope));folder=safe(base()/'qualification-records'/scope);out=[]
    for p in folder.glob('*.json') if folder.exists() else []:
        if not match(RUN,p.stem):continue
        r=read(p);keys(r,'imported_at sha256 data');d=validate_qualification(r['data']);need(r['sha256']==digest(d) and d['scope']==scope and d['run_id']==p.stem);out.append(r)
    return sorted(out,key=lambda r:(datetime.fromisoformat(r['data']['as_of']),r['data']['run_id']),reverse=True)

def qualification_render(scope):
    records=qualification_records(scope)
    if not records:return False
    d=records[0]['data'];body='<p>Historical readiness observation: '+esc(d['as_of'])+' — PARTIAL / NOT_EVALUATED. No independent E2E or compatibility certification.</p>'
    for key,sides in [('flows',('source','target')),('dependencies',('provider','consumer'))]:
        body+='<h2>'+esc(key.title())+'</h2>'+table(['State','Count'],[tr([k,v]) for k,v in sorted(Counter(r['state'] for r in d[key]).items())])
        body+='<div class="scroll">'+table([*sides,'Readiness'],['<tr style="background:'+GATE_COLORS[r['state']]+'">'+''.join('<td>'+esc(r[k] or '—')+'</td>' for k in (*sides,'state'))+'</tr>' for r in d[key]])+'</div>'
    body+='<h2>Contract states</h2>'+table(['State','Count'],[tr([k,v]) for k,v in sorted(d['contract_states'].items())])
    body+='<h2>Potentially impacted repositories: '+esc(d['potential_impact_count'])+'</h2><h2>Observed versions</h2><div class="scroll">'+table(['Repository','Versions','Revision','Dirty'],[tr([r['repo'],', '.join(r['versions']),r['revision'],r['dirty']]) for r in d['repositories']])+'</div>'
    body+='<h2>Recent observations</h2>'+table(['As of','Run'],[tr([r['data']['as_of'],r['data']['run_id']]) for r in records[:20]])
    atomic(base()/'qualification-views'/(scope+'.html'),page('kOA — Qualification readiness (A18)',body));return True

def import_qualification(path):
    d=validate_qualification(read(path));target=base()/'qualification-records'/d['scope']/(d['run_id']+'.json');h=digest(d);record={'imported_at':datetime.now(timezone.utc).isoformat(),'sha256':h,'data':d}
    try:atomic(target,canonical(record),True);state='IMPORTED'
    except FileExistsError:
        old=next((r for r in qualification_records(d['scope']) if r['data']['run_id']==d['run_id']),None)
        if not old or old['sha256']!=h:raise ValueError('QUALIFICATION_RUN_ID_CONFLICT')
        state='ALREADY_IMPORTED'
    dashboard();return {'state':state,'run_id':d['run_id'],'sha256':h}


def main():
    p=argparse.ArgumentParser(); s=p.add_subparsers(dest='cmd',required=True); i=s.add_parser('import'); i.add_argument('--input',required=True); s.add_parser('dashboard'); ci=s.add_parser('contracts-import');ci.add_argument('--input',required=True); di=s.add_parser('discovery-import');di.add_argument('--input',required=True); qi=s.add_parser('qualification-import');qi.add_argument('--input',required=True); a=p.parse_args()
    try: print(json.dumps(import_projection(a.input) if a.cmd=='import' else import_contracts(a.input) if a.cmd=='contracts-import' else import_discovery(a.input) if a.cmd=='discovery-import' else import_qualification(a.input) if a.cmd=='qualification-import' else {'dashboard':str(dashboard())})); return 0
    except Exception as e: print(type(e).__name__+': '+(str(e) if isinstance(e,ValueError) else 'A9_ERROR')); return 2
if __name__=='__main__': raise SystemExit(main())
