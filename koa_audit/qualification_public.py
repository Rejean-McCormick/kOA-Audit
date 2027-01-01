"""Explicit preview of allowlisted qualification observations; no upload or certification."""
import argparse, json, re, html
from datetime import datetime, timezone
from pathlib import Path
from . import ecosystem_diag
V=ecosystem_diag.VERDICTS
HEX=re.compile(r'[a-f0-9]{64}\Z')
RID=re.compile(r'\d{8}T\d{6}Z-[a-f0-9]{8}\Z')
SEL={'Daat':{'local'},'diK':{'local','identites','federation','lecteurs','langues','interfaces'}}
MET={'Daat':('profiles','families','official_documented_routes','not_certified','pytest_exit_code','contracts_exit_code','links_exit_code'),'diK':('passed','failures','errors','skipped','subtests_passed','subtests_failed','tests','exit_code')}
def req(ok,msg):
    if not ok: raise ValueError(msg)
def count(x):
    req(type(x) is int and 0<=x<=10_000_000,'Invalid count'); return x
def token(x,pattern):
    req(isinstance(x,str) and re.fullmatch(pattern,x),'Invalid token'); return x
def utc(x):
    d=datetime.fromisoformat(x.replace('Z','+00:00')); req(d.tzinfo is not None,'Missing timezone'); return d.astimezone(timezone.utc).isoformat(timespec='seconds')
def verdict(x):
    req(x in V,'Invalid verdict'); return x
def project(data, cross):
    req(data['format']=='koa.specialized_observations.v1','Unknown format')
    rows=[]; seen=set()
    for r in data['runs']:
        owner=r['owner']; sel=r['selection']; req(owner in SEL and sel in SEL[owner] and (owner,sel) not in seen,'Unknown/duplicate scope'); seen.add((owner,sel))
        req(r['verification']=='owner_verifier_local_consistency','Missing verification')
        levels=[{'id':token(l['id'],r'[A-Z][0-9]{2}'),'verdict':verdict(l['verdict']),'sha256':token(l['sha256'],HEX)} for l in r['levels']]
        req(0<len(levels)<=30 and len({l['id'] for l in levels})==len(levels),'Invalid levels')
        metrics={k:count(r['metrics'][k]) for k in MET[owner] if k in r['metrics']} if sel=='local' else {}
        rows.append({'owner':owner,'selection':sel,'run_id':token(r['run_id'],RID),'ended_at':utc(r['ended_at']),'version':token(r['version'],r'\d+\.\d+\.\d+(?:[-.][a-zA-Z0-9]+)*'),'verdict':verdict(r['verdict']),'levels':levels,'metrics':metrics,'summary_sha256':token(r['summary_sha256'],HEX)})
    req({('Daat','local'),('diK','local')}.issubset(seen),'Missing local observations')
    req(cross['format']==ecosystem_diag.RECORD_FORMAT and cross['source_kind']=='ecosystem_interrepo_observation','Invalid Audit record')
    integ=cross['integrity']; req(integ['missing_level_results']==0 and integ['consistent_level_results']==15,'Incomplete cross-repository report')
    cov=cross['coverage']; crossrow={'run_id':token(cross['run_id'],RID),'ended_at':utc(cross['ended_at']),'verdict':verdict(cross['reported_verdict']),'version':token(cross['source_version'],r'\d+\.\d+\.\d+(?:[-.][a-zA-Z0-9]+)*'),'repositories_present':count(cov['inventory']['present']),'repositories_declared':count(cov['inventory']['declared']),'routes_detected':count(cov['api']['routes_inbound']),'relations':count(cov['relations']),'levels_consistent':count(integ['consistent_level_results']),'summary_sha256':token(integ['summary_sha256'],HEX)}
    return {'format':'koa.public_qualification.v1','scope':'local_observations_not_external_certification','independent_signature_verified':False,'local_revision_binding':'NOT_VERIFIED','ecosystem_e2e_certification':'NOT_ESTABLISHED','specialized':rows,'cross_repository':crossrow}
LABEL={'pytest_exit_code':'Suite pytest — code de sortie / Exit code','contracts_exit_code':'Contrats — code de sortie / Exit code','links_exit_code':'Liens documentaires — code de sortie / Exit code','profiles':'Profils / Profiles','families':'Familles / Families','official_documented_routes':'Routes documentées / Documented routes','not_certified':'Profils non certifiés / Uncertified profiles','passed':'Tests réussis / Passed','failures':'Échecs / Failures','errors':'Erreurs / Errors','skipped':'Ignorés / Skipped','subtests_passed':'Sous-tests réussis / Passed subtests','subtests_failed':'Sous-tests échoués / Failed subtests','tests':'Tests principaux / Main tests','exit_code':'Code de sortie / Exit code'}
def render(data):
    e=lambda x:html.escape(str(x))
    c=data['cross_repository']; cards=[]
    for r in data['specialized']:
        numbers=''.join(f'<li>{e(LABEL[k])}: <strong>{e(v)}</strong></li>' for k,v in r['metrics'].items())
        levels=' · '.join(f'{e(l["id"])} {e(l["verdict"])}' for l in r['levels'])
        cards.append(f'<article><h3>{e(r["owner"])} — {e(r["selection"])} <span>{e(r["verdict"])}</span></h3><p>{e(r["ended_at"])} · v{e(r["version"])}</p><p>{levels}</p><ul>{numbers}</ul><small>SHA-256: <code>{e(r["summary_sha256"])}</code></small></article>')
    return '''<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>kOA — Qualifications locales / Local qualifications</title><style>body{font:16px/1.55 system-ui,sans-serif;background:#101827;color:#edf1f7;margin:auto;max-width:960px;padding:24px}a{color:#a9d9ff}article{background:#192438;border:1px solid #41516a;padding:18px;margin:14px 0;border-radius:8px}h1{font-size:2rem}h3 span{font-size:.9rem;color:#f0d39a}code{overflow-wrap:anywhere}small{color:#c5cfdf}li{margin:4px 0}</style><main><nav><a href="http://127.0.0.1:47653/" target="_blank" rel="noopener noreferrer" aria-label="Ouvrir Wormhole" title="Ouvrir Wormhole"><strong>kOA</strong></a> · <a href="observations.html">Observations</a> · <a href="publications/index.html">Publications</a> · <a href="data/qualifications.json">JSON</a></nav><p>kOA DIGITAL ECOSYSTEM</p><h1>Qualifications locales / Local qualifications</h1><p>Observations d’ingénierie datées, non certifiées par un tiers. Les empreintes établissent une cohérence locale, pas une signature indépendante. La liaison à une révision Git et la certification E2E ne sont pas établies.</p><p lang="en">Dated engineering observations, not third-party certification. Hashes represent local consistency, not independent signatures. Git revision binding and ecosystem E2E certification are not established.</p><h2>Qualification transversale / Cross-repository</h2>'''+f'<article><h3>kOA-Diag — {e(c["verdict"])}</h3><p>{e(c["ended_at"])} · v{e(c["version"])}</p><p>{c["repositories_present"]}/{c["repositories_declared"]} dépôts présents / repositories present · {c["routes_detected"]} routes détectées / detected routes · {c["relations"]} relations · {c["levels_consistent"]} résultats cohérents / consistent results.</p><small>SHA-256: <code>{e(c["summary_sha256"])}</code></small></article>'+'''<h2>Diagnostics spécialisés / Owner diagnostics</h2><p>Les campagnes ciblées recouvrent la suite native : ne pas additionner les compteurs. WARN et SKIP restent visibles. Aucun test local ne certifie une connexion externe ou un déploiement de production.</p><p lang="en">Targeted campaigns overlap the native suite; do not add counts. WARN and SKIP remain visible. Local tests do not certify external connections or production deployments.</p>'''+''.join(cards)+'</main></html>\n'
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--specialized',type=Path,required=True);p.add_argument('--ecosystem-run',required=True);p.add_argument('--preview',type=Path,required=True);a=p.parse_args()
    req(RID.fullmatch(a.ecosystem_run),'Invalid run'); req('docs' not in {p.casefold() for p in a.preview.resolve().parts},'Preview outside docs required')
    cross=ecosystem_diag.private_store()/'records'/(a.ecosystem_run+'.json')
    data=project(json.loads(a.specialized.read_text(encoding='utf-8')),json.loads(cross.read_text(encoding='utf-8')))
    a.preview.mkdir(parents=True,exist_ok=False);(a.preview/'data').mkdir();(a.preview/'data'/'qualifications.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');(a.preview/'validations.html').write_text(render(data),encoding='utf-8');print(a.preview)
if __name__=='__main__': main()
