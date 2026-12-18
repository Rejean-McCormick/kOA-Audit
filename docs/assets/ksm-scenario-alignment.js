/* Editorial relation index. Local observation is a separate read-only surface. */
(() => {
  'use strict';
  const $=id=>document.getElementById(id), root='https://koaliscenariomosaic.netlify.app/';
  const local=location.hostname==='127.0.0.1'&&location.protocol==='http:';
  const selected=new URLSearchParams(location.search).get('ksm-world');
  let filter=selected&&/^ksm-[a-z0-9-]+$/.test(selected)?selected:'';
  let registry=null, observation=null, unavailable=false, graphContext=null, appContext=null;
  const lang=()=>window.kOA_I18N?.language==='en'?'en':'fr';
  const t=(fr,en)=>lang()==='fr'?fr:en;
  const node=(tag,cls,txt)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(txt!==undefined)e.textContent=txt;return e;};
  const labels={
    native_chain:['Chaîne native KSM','KSM native chain'], ksm_forward:['Commande KSM · contrat de référence','KSM command · reference contract'],
    ksm_return:['Retour KSM spécifique · pas le contrat générique','Specific KSM return · not the generic contract'],
    composition:['Composition du World Pack','World Pack composition'],projection:['Projection Kristal des sources','Kristal source projection'],
    knowledge_context:['Contexte de connaissance','Knowledge context'],scenario_context:['Contexte du scénario','Scenario context'],presentation:['Présentation','Presentation']
  };
  const label=s=>labels[s]?.[lang()==='fr'?0:1]||'';
  const matchPin=data=>registry&&['owner_repository','owner_commit','source_sha256'].every(k=>data?.[k]===registry.architecture[k]);
  const publicURL=(w,localLink=false)=>{
    const u=new URL(lang()+'/worlds/'+w.world_key+'/',localLink?'http://localhost:4321/':root);return u.href;
  };
  const anchor=(text,href)=>{const a=node('a','ksma-link',text);a.href=href;a.target='_blank';a.rel='noopener noreferrer';return a;};
  function card(w,scopes) {
    const el=node('article','ksma-card');
    el.append(node('h4','',w.title[lang()]),node('p','',w.intent[lang()]));
    const chips=node('div','ksma-chips');for(const s of new Set(scopes))chips.append(node('span','ksma-chip',label(s)));el.append(chips);
    const obs=observation?.state==='verified'?observation.worlds.find(x=>x.world_key===w.world_key):null;
    el.append(node('p','ksma-count',obs?
      t(obs.resolved+'/'+w.stages+' dossiers · '+obs.tasks_completed+'/'+w.tasks+' tâches · '+obs.events+' événements',obs.resolved+'/'+w.stages+' cases · '+obs.tasks_completed+'/'+w.tasks+' tasks · '+obs.events+' events'):
      t(w.stages+' étapes prévues · '+w.tasks+' tâches prévues',w.stages+' planned stages · '+w.tasks+' planned tasks')));
    if(obs?.skipped_detours)el.append(node('p','ksma-warning',t(obs.skipped_detours+' détour(s) pause/reprise non observé(s).',obs.skipped_detours+' hold/resume detour(s) not observed.')));
    const links=node('div','ksma-links');
    links.append(anchor(local?t('Voir dans Mosaic local','Open local Mosaic'):t('Voir le scénario','View scenario'),publicURL(w,local)));
    if(local)links.append(anchor(t('Mosaic public','Public Mosaic'),publicURL(w)));
    const initiative=(local?'http://127.0.0.1:21120':'https://initkoa.org')+(lang()==='fr'?'/fr/connections':'/connections')+'?type=worlds&world='+encodeURIComponent(w.world_key);
    links.append(anchor(t('Connexions initkOA','initkOA Connections'),initiative));
    el.append(links);return el;
  }
  function heading(holder,title){
    const h=node('div','ksma-heading');h.append(node('h3','',title));
    if(filter){const w=registry.worlds.find(w=>w.world_key===filter);const b=node('button','ksma-clear',t('Tous les scénarios','All scenarios'));b.type='button';b.addEventListener('click',()=>{filter='';render();});h.append(b);if(w)h.append(node('p','ksma-selected',t('Filtre : ','Filter: ')+w.title[lang()]));}
    holder.append(h);
  }
  function notice(holder){
    holder.append(node('p','ksma-note',t('Associations éditoriales à la cartographie figée. Les retours KSM utilisent leur propre interface ; aucune équivalence de contrat générique ni qualification de dépôt n’est déduite.','Editorial associations to the pinned architecture. KSM returns use their own interface; no generic-contract equivalence or repository qualification is inferred.')));
    if(local)holder.append(node('p','ksma-note',observation?.state==='verified'?
      t('Relevé synthétique local daté : ','Dated local synthetic observation: ')+new Date(observation.captured_at).toLocaleString(lang()==='fr'?'fr-CA':'en-CA')+
      t(' · '+observation.totals.events+' événements corroborés · '+observation.totals.skipped_detours+' détours non observés.',' · '+observation.totals.events+' corroborated events · '+observation.totals.skipped_detours+' detours not observed.'):
      t('Relevé local absent ou non conforme. Les données restent éditoriales.','Local observation missing or invalid. Data remains editorial.')));
  }
  function renderGraph(){
    const holder=$('ksm-alignment-catalog');if(!holder||!graphContext)return;
    holder.replaceChildren();
    const {path,chosen,data}=graphContext;
    if(!registry||!matchPin(data)){holder.append(node('p','ksma-note',unavailable||registry?t('Alignement indisponible : registre ou référence différent.','Alignment unavailable: registry or reference mismatch.'):t('Chargement des scénarios associés…','Loading related scenarios…')));return;}
    const kind=chosen?.kind, val=chosen?.value;
    const ref=kind==='link'?val.from+'>'+val.to:val?.id;
    const title=val?.label?.[lang()]||path.title[lang()];
    heading(holder,t('Scénarios associés · ','Related scenarios · ')+title);notice(holder);
    const matches=registry.worlds.filter(w=>!filter||w.world_key===filter).map(w=>({w,rel:w.relations.filter(r=>r.path===path.id&&(!kind||(r.kind===kind&&r.ref===ref)))})).filter(x=>x.rel.length);
    const grid=node('div','ksma-grid');
    for(const {w,rel} of matches)grid.append(card(w,rel.map(r=>r.scope)));
    holder.append(node('p','ksma-count',matches.length+' / 13 '+t('scénarios associés à cette sélection','scenarios associated with this selection')));
    if(!matches.length)holder.append(node('p','ksma-note',t('Aucune association explicite pour cette sélection.','No explicit association for this selection.')));
    holder.append(grid);
    const aside=$('focus-detail');if(aside){
      aside.querySelector('.ksma-inspector')?.remove();
      const jump=node('a','ksma-inspector',t('Explorer les scénarios liés','Explore related scenarios')+' ('+matches.length+')');
      jump.href='#ksm-alignment-catalog';jump.addEventListener('click',e=>{e.preventDefault();holder.scrollIntoView({block:'start',behavior:'smooth'});});aside.append(jump);
    }
  }
  function renderApp(){
    if(!appContext)return;
    const {holder,repo}=appContext;
    if(!holder.isConnected)return;
    holder.querySelector('.ksma-app')?.remove();
    if(!registry)return;
    const section=node('section','ksma-catalog ksma-app');section.dataset.noTranslate='';
    if(!graphContext||!matchPin(graphContext.data)){section.append(node('p','ksma-note',t('Référence d’alignement non vérifiée.','Alignment reference not verified.')));holder.append(section);return;}
    heading(section,t('Scénarios associés à cette application','Scenarios associated with this application'));
    const matches=registry.worlds.filter(w=>!filter||w.world_key===filter).map(w=>({w,a:w.apps.find(a=>a.repo===repo)})).filter(x=>x.a);
    notice(section);
    const grid=node('div','ksma-grid');for(const {w,a} of matches)grid.append(card(w,[a.scope]));
    if(!matches.length)section.append(node('p','ksma-note',t('Aucun scénario associé dans ce registre.','No scenario association in this registry.')));
    section.append(grid);holder.append(section);
  }
  function render(){renderGraph();renderApp();}
  window.KSMAlignment={graph(path,chosen,data){graphContext={path,chosen,data};render();},app(holder,repo){appContext={holder,repo};renderApp();}};
  async function load(){
    try{
      const r=await fetch('data/ksm-scenario-alignment.v1.json',{cache:'no-cache'});if(!r.ok)throw 0;
      const x=await r.json();
      if(x.format!=='koa.ksm.scenario-alignment.v1'||x.universe!=='koali-scenario-mosaic'||x.links.mosaic!==root||!Array.isArray(x.worlds)||x.worlds.length!==13||new Set(x.worlds.map(w=>w.world_key)).size!==13||x.worlds.some(w=>!/^ksm-[a-z0-9-]+$/.test(w.world_key)))throw 0;
      registry=x;
      if(!registry.worlds.some(w=>w.world_key===filter))filter='';
    }catch{unavailable=true;}
    render();
    if(local&&registry)try{
      const r=await fetch('/api/ksm/scenario-alignment',{cache:'no-store',redirect:'error'});if(!r.ok)throw 0;
      const x=await r.json();if(x.local_only===true&&x.format==='koa.ksm.local-observation.v1'&&x.state==='verified'&&x.worlds.length===13&&x.registry_sha256&&x.totals)observation=x;
    }catch{/* No private data in public fallback. */}
    render();
  }
  window.addEventListener('koa:languagechange',render);load();
})();
