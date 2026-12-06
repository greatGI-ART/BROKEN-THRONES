// Keeps a copy of the game so the installed app opens without internet.
// The game page itself is always fetched fresh first, so new builds arrive as soon as you are online.
const CACHE = 'broken-thrones-v1';
self.addEventListener('install', e => { self.skipWaiting(); });
self.addEventListener('activate', e => { e.waitUntil(self.clients.claim()); });
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  const page = req.mode === 'navigate' || /\.(html|json)$/.test(new URL(req.url).pathname);
  if (page) {
    // network first for the game page and version file
    e.respondWith(fetch(req).then(r => { const c = r.clone(); caches.open(CACHE).then(k => k.put(req, c)); return r; })
      .catch(() => caches.match(req).then(r => r || caches.match('./'))));
  } else {
    // paintings, music and icons: from the cache when we have them
    e.respondWith(caches.match(req).then(hit => hit || fetch(req).then(r => {
      if (r.ok && r.status === 200) { const c = r.clone(); caches.open(CACHE).then(k => k.put(req, c)); }
      return r;
    })));
  }
});
