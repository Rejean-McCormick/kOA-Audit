/* Language-preserving contextual backlink from the public Audit graph. */
(() => {
  'use strict';
  const appData=fetch('data/koa-connections.json',{cache:'no-store'}).then(r=>r.ok?r.json():null).catch(()=>null);
  const language=()=>document.documentElement.lang==='en'?'en':'fr';
  const home=['127.0.0.1','localhost','[::1]'].includes(location.hostname)?'http://127.0.0.1:21120':'https://initkoa.org';
  const updateLinks=()=>document.querySelectorAll('a[data-koa-connections-link]').forEach(a=>{
    a.href='connections.html?lang='+language();
  });
  updateLinks();
  window.addEventListener('koa:languagechange',updateLinks);
  appData.then(data=>{
    if(!data||!Array.isArray(data.repositories))return;
    const detail=document.getElementById('detail');
    if(!detail)return;
    const apply=()=>{
      const heading=detail.querySelector('h3'),actions=detail.querySelector('.detail-links');
      if(!heading||!actions)return;
      const name=heading.textContent.trim().toLowerCase();
      const repo=data.repositories.find(r=>r.name.toLowerCase()===name||r.audit_slug?.toLowerCase()===name);
      let a=actions.querySelector('[data-koa-context]');
      if(!repo){a?.remove();return;}
      if(!a){a=document.createElement('a');a.target='_blank';a.rel='noopener noreferrer';a.className='secondary-link';a.dataset.koaContext='true';actions.append(a);}
      const url=home+(language()==='fr'?'/fr/connections':'/connections')+'?'+new URLSearchParams({type:'applications',q:repo.name});
      const label=language()==='en'?'↗ Explore context in The kOA Initiative':'↗ Explorer le contexte dans The kOA Initiative';
      if(a.href!==url)a.href=url;
      if(a.textContent!==label)a.textContent=label;
    };
    new MutationObserver(apply).observe(detail,{childList:true,subtree:true});
    window.addEventListener('koa:languagechange',apply);
    apply();
  });
})();
