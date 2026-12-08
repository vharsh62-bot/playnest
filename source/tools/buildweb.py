# builds the website files from playnest.html: adds install tags + an always-fresh service worker
import re,sys
ver=sys.argv[1]
W='/home/claude/webpkg/playnest'
s=open('/home/claude/pn/playnest.html').read();old=open(W+'/index.html').read()
a=old.find('<title>Playnest</title>')+len('<title>Playnest</title>');b=old.find('<link rel="icon" type="image/png" href="icon-192.png">')+len('<link rel="icon" type="image/png" href="icon-192.png">\n')
head=old[a:b];assert 'manifest.webmanifest' in head
sw='<script>if("serviceWorker"in navigator)addEventListener("load",()=>{const had=!!navigator.serviceWorker.controller;let rl=0;navigator.serviceWorker.addEventListener("controllerchange",()=>{if(had&&!rl){rl=1;location.reload()}});navigator.serviceWorker.register("sw.js",{updateViaCache:"none"}).then(r=>{r.update();document.addEventListener("visibilitychange",()=>{if(!document.hidden)r.update()})}).catch(()=>{})})</script>'
s=s.replace('<title>Playnest</title>','<title>Playnest</title>'+head,1);i=s.rfind('</body>');s=s[:i]+sw+s[i:]
open(W+'/index.html','w').write(s)
open(W+'/sw.js','w').write('''const C="playnest-v'''+ver+'''",F=["./","index.html","manifest.webmanifest","icon-192.png","icon-512.png","apple-touch-icon.png"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(C).then(c=>Promise.all(F.map(f=>fetch(f,{cache:"no-cache"}).then(r=>c.put(f,r))))).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!=C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
/* always ask the server for the newest copy first (no stale browser cache); use the saved copy only when offline */
self.addEventListener("fetch",e=>{const u=new URL(e.request.url);if(e.request.method!="GET"||u.origin!=location.origin)return;
  e.respondWith(fetch(e.request,{cache:"no-cache"}).then(r=>{if(r.ok){const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp))}return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||caches.match("index.html"))))});
''')
print('built v'+ver)
