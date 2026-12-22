const C='firstsit-10',B='/exam-prep/',CORE=['assets/study.js','assets/app.js','assets/study.css','assets/ui.css','assets/fonts/fraunces.woff2','assets/fonts/dm-sans.woff2','assets/fonts/noto-kufi-arabic.woff2','assets/fonts/plex-arabic-400.woff2','assets/fonts/plex-arabic-500.woff2','assets/fonts/plex-arabic-600.woff2','assets/fonts/plex-arabic-700.woff2','free.json','exam.json','guide.json','acc/study/','pcc/study/'];
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>Promise.allSettled(CORE.map(u=>c.add(new Request(B+u,{cache:'reload'}))))))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>(x.startsWith('coachready-')||x.startsWith('firstsit-'))&&x!==C).map(x=>caches.delete(x)))).then(()=>clients.claim())));
/* always the newest version when there is a connection; the saved copy only without one. Addresses are stored without their query, so private links are never kept */
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!=='GET'||u.origin!==location.origin||!u.pathname.startsWith(B))return;
 const put=r=>{if(r.ok&&r.type==='basic'&&!r.redirected){const k=r.clone();e.waitUntil(caches.open(C).then(c=>c.put(u.pathname,k)))}return r};
 const slow=new Promise(r=>setTimeout(()=>caches.match(u.pathname).then(h=>h&&r(h)),6000));
 e.respondWith(Promise.race([fetch(q).then(put),slow]).catch(async()=>await caches.match(u.pathname)||Response.error()))});
