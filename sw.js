// Keeps the app's own pages on the phone so the camera and map open with no signal.
// Network first for the app's pages, so updates arrive whenever there is a connection.
const C='qs-v1',LIB='qs-lib-v1',OFFC='qs-off-v1';
const LIBS=['https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css','https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js'];
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(Promise.all([caches.open(C).then(c=>c.addAll(['camera.html','wmm.js','index.html']).catch(()=>{})),caches.open(LIB).then(c=>c.addAll(LIBS).catch(()=>{}))]))});
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
// map pieces saved for offline use: the saved copy first, so a weak signal doesn't stall the map
const SAVED=/^https:\/\/(maps-cartes\.services\.geo\.ca|gis\.energy\.gov\.ab\.ca)\//;
const LIBH=/^https:\/\/(cdnjs\.cloudflare\.com|fonts\.googleapis\.com|fonts\.gstatic\.com)\//;
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=r.url;
  if(new URL(u).origin===location.origin){
    e.respondWith(fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp))}return res}).catch(()=>caches.match(r,{ignoreSearch:true}).then(m=>m||caches.match('camera.html'))));return}
  if(SAVED.test(u)){e.respondWith(caches.open(OFFC).then(c=>c.match(u)).then(m=>m||fetch(r)));return}
  if(LIBH.test(u)){e.respondWith(caches.open(LIB).then(c=>c.match(u).then(m=>m||fetch(r).then(res=>{if(res.ok&&res.type!=='opaque')c.put(u,res.clone());return res}))));return}
});
