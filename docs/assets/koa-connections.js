(() => {
  'use strict';
  const $=id=>document.getElementById(id), params=new URLSearchParams(location.search);
  const local=['127.0.0.1','localhost','[::1]'].includes(location.hostname);
  let language=params.get('lang')==='en'?'en':'fr', tab='all', data, translations, worlds=[], selected=null;
  const labels={all:['Tout','All'],worlds:['Worlds','Worlds'],journeys:['Parcours','Journeys'],applications:['Applications','Applications'],architecture:['Chaînes fonctionnelles','Functional chains'],evidence:['Preuves','Evidence']};
  const t=(fr,en)=>language==='fr'?fr:en;
  const norm=s=>String(s).normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
  const el=(tag,cls,value)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(value!==undefined)n.textContent=String(value);return n;};
  const link=(text,href,external=false)=>{const a=el('a','',text);a.href=href;if(external){a.target='_blank';a.rel='noopener noreferrer';}return a;};
  const home=()=>local?'http://127.0.0.1:21120':'https://initkoa.org';
  const site=(q={})=>home()+(language==='fr'?'/fr/connections':'/connections')+'?'+new URLSearchParams(q);
  const chainHref=id=>home()+(language==='fr'?'/fr':'')+'/ecosystem/functional-chains/'+encodeURIComponent(id.replace('chain:',''));
  const graph=(p,world)=>'index.html?'+new URLSearchParams({lang:language,parcours:p.replace('path:',''),...(world?{'ksm-world':world}:{})})+'#cartographie';
  const app=(r,world)=>'index.html?'+new URLSearchParams({lang:language,app:r.audit_slug,...(world?{'ksm-world':world}:{})})+'#apps';
  const mosaic=k=>(local?'http://localhost:4321':'https://koaliscenariomosaic.netlify.app')+'/'+language+'/worlds/'+k+'/';
  const words=w=>[w.title.fr,w.title.en,w.intent.fr,w.intent.en,w.world_key,...w.chains,...w.apps.map(a=>a.repo),...w.keywords].join(' ');
  const forPath=id=>worlds.filter(w=>w.relations.some(r=>r.path===id.replace('path:','')));
  const forApp=id=>worlds.filter(w=>w.apps.some(a=>a.repo===id));
  const forChain=id=>worlds.filter(w=>w.chains.includes(id.replace('chain:','')));
  function setLanguage(lang){
    language=lang==='en'?'en':'fr';document.documentElement.lang=language;
    const url=new URL(location.href);url.searchParams.set('lang',language);try{history.replaceState(null,'',url.pathname+url.search+url.hash);}catch{}
    document.querySelectorAll('[data-lang]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.lang===language)));
    $('back-graph').href='index.html?lang='+language+'#cartographie';
    $('bridge-initkoa').href=site(selected?{type:'worlds', [selected.key]:selected.value}:{});
    $('bridge-initiative').href=home()+(language==='fr'?'/fr':'/initiative');
    $('bridge-architecture').href=home()+(language==='fr'?'/fr':'')+'/ecosystem/functional-chains';
    $('bridge-search').placeholder=t('Hôpital, Orgo, FC-12, Kristal…','Hospital, Orgo, FC-12, Kristal…');
    document.title=t('kOA Connections · Connexions de l’écosystème','kOA Connections · Ecosystem directory');
    for(const f of document.querySelectorAll('[data-bridge-anchor]'))f.href='index.html?lang='+language+f.dataset.bridgeAnchor;
    renderFilters();renderCards();
  }
  function renderFilters(){
    const box=$('bridge-filters');box.replaceChildren();
    for(const [key,names] of Object.entries(labels)){
      const b=el('button','',t(...names));b.type='button';b.setAttribute('aria-pressed',String(key===tab));
      b.addEventListener('click',()=>{tab=key;selected=null;renderFilters();renderCards();});box.append(b);
    }
  }
  function rows(){
    if(!data)return [];
    return [
      ...worlds.map(w=>({kind:'worlds',world:w,title:w.title[language],description:w.intent[language],tags:words(w),status:t('Scénario synthétique · pas une preuve de déploiement','Synthetic scenario · not deployment evidence'),href:mosaic(w.world_key),external:true,graph:graph(w.primary_path,w.world_key),siteLink:site({type:'worlds',world:w.world_key}),related:w.chains.map(id=>({label:id,href:chainHref(id),external:true}))})),
      ...data.paths.map(p=>{const l=translations.paths[p.id],relatedWorlds=forPath(p.id);return {kind:'journeys',title:l.title[language],description:l.description[language],tags:[p.id,p.spine_repositories.join(' '),l.title.en,l.title.fr,l.description.en,l.description.fr,...relatedWorlds.map(words)].join(' '),status:t('Parcours daté · pas une preuve d’exécution','Dated path · not execution evidence'),
        href:graph(p.id),external:false,siteLink:site({type:'journeys',q:p.id.replace('path:','')}),worldFilter:{key:'path',value:p.id.replace('path:',''),count:relatedWorlds.length},related:data.crosswalks.filter(c=>c.to===p.id).map(c=>({label:c.from.replace('chain:',''),href:chainHref(c.from),external:true}))};}),
      ...data.repositories.map(r=>{const l=translations.repositories[r.id],relatedWorlds=forApp(r.repository);return {kind:'applications',title:r.name,description:l[language],tags:[r.repository,r.target_family,r.id,l.fr,l.en,...relatedWorlds.map(words)].join(' '),status:r.in_audit_reference_inventory?t('Inventaire de référence de l’audit','Audit reference inventory'):t('Conception cible seulement · hors inventaire de référence','Target design only · outside audit reference inventory'),
        href:r.audit_app_url?app(r):home()+(language==='fr'?'/fr':'')+'/ecosystem/functional-chains',external:!r.audit_app_url,siteLink:site({type:'applications',q:r.name}),worldFilter:{key:'repo',value:r.repository,count:relatedWorlds.length}};}),
      ...data.chains.map(c=>{const l=translations.chains[c.id],relatedWorlds=forChain(c.id);return {kind:'architecture',title:c.id.replace('chain:','')+' — '+l.title[language],description:l.description[language],tags:[c.id,l.title.en,l.title.fr,l.description.en,l.description.fr,...relatedWorlds.map(words)].join(' '),status:t('Conception cible · non qualifiée','Target design · not qualified'),href:chainHref(c.id),external:true,worldFilter:{key:'chain',value:c.id.replace('chain:',''),count:relatedWorlds.length},
        related:data.crosswalks.filter(x=>x.from===c.id).map(x=>({label:translations.paths[x.to].title[language],href:graph(x.to),external:false}))};}),
      {kind:'evidence',title:t('Validations publiques','Public evidence checks'),description:t('Dossiers datés et leur portée','Dated records and their scope'),status:t('Voir les preuves d’origine','Read evidence at its source'),href:'index.html?lang='+language+'#validations',external:false,tags:'evidence validations tests reports preuves',siteLink:site({type:'evidence'})}
    ];
  }
  function renderCards(){
    if(!data)return;
    const filter=norm($('bridge-search').value).trim().split(/\s+/).filter(Boolean);
    const items=rows().filter(r=>{
      if(tab!=='all'&&r.kind!==tab)return false;
      if(selected){const w=r.world;if(!w)return false;
        if(selected.key==='world'&&w.world_key!==selected.value)return false;
        if(selected.key==='repo'&&!w.apps.some(a=>a.repo===selected.value))return false;
        if(selected.key==='chain'&&!w.chains.includes(selected.value))return false;
        if(selected.key==='path'&&!w.relations.some(a=>a.path===selected.value))return false;
      }
      return filter.every(v=>norm(r.title+' '+r.description+' '+r.tags).includes(v));
    });
    $('bridge-count').textContent=t(items.length+' correspondances',items.length+' connections');
    const c=$('bridge-records');c.replaceChildren();
    for(const r of items){
      const card=el('article','bridge-card');card.append(el('span','kind',t(...labels[r.kind])),el('h2','',r.title),el('p','',r.description),el('p','status',r.status));
      const actions=el('div','actions');
      const primary=r.kind==='worlds'?t('Voir dans Mosaic ↗','Open in Mosaic ↗'):r.kind==='architecture'?t('Voir la chaîne ↗','Open chain ↗'):r.kind==='evidence'?t('Voir les preuves →','Open evidence →'):t('Voir la fiche →','Open record →');
      actions.append(link(primary,r.href,r.external));if(r.graph)actions.append(link('kOA Graph →',r.graph));
      if(r.siteLink)actions.append(link(t('Contexte sur initkoa.org ↗','Context on initkoa.org ↗'),r.siteLink,true));card.append(actions);
      if(r.worldFilter?.count){const f=r.worldFilter,b=el('button','bridge-related-button',t(f.count+' Worlds associés',f.count+' related Worlds'));b.type='button';b.addEventListener('click',()=>{selected={key:f.key,value:f.value};tab='worlds';$('bridge-search').value='';renderFilters();renderCards();});card.append(b);}
      if(r.related?.length){const related=el('div','crosswalk',t('Correspondances éditoriales proposées : ','Proposed editorial crosswalks: '));r.related.forEach(x=>related.append(link(x.label,x.href,x.external)));card.append(related);}
      c.append(card);
    }
    if(!items.length)c.append(el('p','',t('Aucun résultat.','No matching connections.')));
    const holder=$('bridge-selection');holder.replaceChildren();
    if(selected){const label=selected.key==='world'?worlds.find(w=>w.world_key===selected.value)?.title[language]:selected.value;holder.append(el('strong','',label));const b=el('button','bridge-related-button',t('Tous les Worlds','All Worlds'));b.type='button';b.addEventListener('click',()=>{selected=null;renderCards();});holder.append(b);}
    $('bridge-initkoa').href=site(selected?{type:'worlds',[selected.key]:selected.value}:tab==='all'?{}:{type:tab});
  }
  async function get(url){const r=await fetch(url,{cache:'no-store'});if(!r.ok)throw Error('HTTP '+r.status);return r.json();}
  async function load(){
    const [d,l,w]=await Promise.all([get('data/koa-connections.json'),get('data/koa-connections-localization.v1.json'),get('data/koa-world-connections.v1.json')]);
    if(d.schema!=='koa.connections.public-navigation.v1'||l.format!=='koa.connections.localization.v1'||w.format!=='koa.connections.worlds.v1'||w.worlds.length!==13)throw Error('Schema mismatch');
    for(const r of d.repositories)if(l.repositories[r.id]?.en!==r.target_role||!l.repositories[r.id]?.fr)throw Error('Repository translation/source mismatch');
    for(const c of d.chains)if(l.chains[c.id]?.title.en!==c.title_en||l.chains[c.id]?.description.en!==c.outcome||!l.chains[c.id]?.title.fr||!l.chains[c.id]?.description.fr)throw Error('Chain translation/source mismatch');
    for(const p of d.paths)if(l.paths[p.id]?.title.en!==p.title_en||l.paths[p.id]?.description.en!==p.summary_en||!l.paths[p.id]?.title.fr||!l.paths[p.id]?.description.fr)throw Error('Path translation/source mismatch');
    data=d;translations=l;worlds=w.worlds;
    if(labels[params.get('type')])tab=params.get('type');
    const world=params.get('world');if(worlds.some(w=>w.world_key===world)){selected={key:'world',value:world};tab='worlds';}
    else if(tab==='worlds')for(const k of ['repo','chain','path'])if(params.get(k)){selected={key:k,value:params.get(k)};break;}
    $('bridge-search').value=params.get('q')||(tab!=='worlds'?params.get('repo'):'')||'';
    setLanguage(language);
  }
  $('bridge-search').addEventListener('input',()=>{selected=null;renderCards();});
  document.querySelectorAll('[data-lang]').forEach(b=>b.addEventListener('click',()=>setLanguage(b.dataset.lang)));
  setLanguage(language);
  load().catch(e=>{$('bridge-count').textContent=t('Répertoire bilingue indisponible : vérifier les données locales.','Bilingual directory unavailable: check local data.');console.error('kOA Connections',e);});
})();
