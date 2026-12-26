// Mushtari Gemstone app: lets the site install as an app; pages always come fresh from the network, cache only when offline.
const CACHE='mg-app-v2';
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(['/','/icon-192.png'])).then(()=>self.skipWaiting()));});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==CACHE).map(x=>caches.delete(x)))).then(()=>self.clients.claim()));});
self.addEventListener('fetch',e=>{
  const r=e.request; if(r.method!=='GET'||new URL(r.url).origin!==location.origin) return;
  e.respondWith(fetch(r).then(res=>{ if(r.mode==='navigate'&&res.ok){const cp=res.clone();caches.open(CACHE).then(c=>c.put(r,cp));} return res; })
    .catch(()=>caches.match(r).then(m=>m||caches.match('/'))));
});
