// Blu Presenta: keeps the demo working with no internet and makes it installable.
const CACHE = 'blu-presenta-v3';
const SHELL = ['/demo/', '/demo/manifest.webmanifest', '/icons/icon-192.png', '/icons/icon-512.png', '/icons/favicon-32.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
const saved = r => caches.match(r, { ignoreSearch: true }).then(m => m || (r.mode === 'navigate' ? caches.match('/demo/') : undefined));
self.addEventListener('fetch', e => {
  const r = e.request; if (r.method !== 'GET') return;
  const u = new URL(r.url);
  const fonts = u.hostname === 'fonts.googleapis.com' || u.hostname === 'fonts.gstatic.com';
  if (u.origin !== location.origin && !fonts) return;
  // Newest copy when the network answers within 3 s; otherwise the saved copy, so a weak signal never stalls the demo.
  const net = fetch(r).then(res => { if (res.ok || res.type === 'opaque') { const cp = res.clone(); caches.open(CACHE).then(c => c.put(r, cp)); } return res; });
  const slow = new Promise(done => setTimeout(done, 3000)).then(() => saved(r));
  e.respondWith(Promise.race([net.catch(() => undefined), slow]).then(res => res || saved(r)).then(res => res || net).catch(() => Response.error()));
});
