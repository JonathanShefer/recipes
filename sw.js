// Offline support: app files network-first with a 3 s timeout (then cache), photos and fonts cache-first.
const APP = "recipes-app-v14", MEDIA = "recipes-media-v14";
const SHELL = ["./", "index.html", "data.js", "rank.js", "manifest.webmanifest", "icon-192.png", "icon-512.png", "apple-touch-icon.png"];
self.addEventListener("install", e => { e.waitUntil(caches.open(APP).then(c => c.addAll(SHELL))); self.skipWaiting(); });
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== APP && k !== MEDIA).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin === location.origin) {
    e.respondWith((async () => {
      const cache = await caches.open(APP);
      const hit = await cache.match(req, { ignoreSearch: true });
      // only complete 200 responses are stored; a 404/206 never replaces a good copy
      const net = fetch(req).then(res => {
        if (res.status === 200) cache.put(req, res.clone()).catch(() => {});
        else if (hit) return hit;
        return res;
      });
      e.waitUntil(net.catch(() => {}));
      try {
        if (!hit) return await net;
        return await Promise.race([net, new Promise((_, no) => setTimeout(no, 3000))]);
      } catch (_) {
        return hit || (await cache.match("index.html")) || Response.error();
      }
    })());
    return;
  }
  e.respondWith(caches.open(MEDIA).then(c => c.match(req).then(hit => hit || fetch(req).then(res => { if (res.ok || res.type === "opaque") c.put(req, res.clone()); return res; }))));
});
