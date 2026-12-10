// Offline support: keeps the game playable without a connection.
// The page is fetched fresh whenever we're online (so an update shows up on the next open);
// the saved copy is used offline or when the network is very slow. Icons, fonts and the manifest
// come from the cache and refresh in the background. The fonts are self-hosted, so nothing
// is fetched from other sites.
// Bump VERSION to make installed copies drop the old cache.
const VERSION = 'lpr-v4';
const ASSETS = ['./', './index.html', './manifest.webmanifest', './icons/icon-192.png', './icons/icon-512.png',
  './icons/icon-maskable-512.png', './icons/apple-touch-icon.png', './icons/favicon-32.png',
  './fonts/archivo-latin.woff2', './fonts/archivo-latin-ext.woff2', './fonts/inter-latin.woff2',
  './fonts/inter-latin-ext.woff2', './fonts/inter-cyrillic.woff2', './fonts/inter-cyrillic-ext.woff2'];
const PAGE_TIMEOUT = 4000;

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(VERSION).then((c) => c.addAll(ASSETS.map((u) => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting()));
});

// drops older caches, including the Google Fonts cache from before the fonts were self-hosted
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys()
    // other games share this site (set0panda.github.io) and its caches: only ever delete our own
    .then((keys) => Promise.all(keys.filter((k) => k.startsWith('lpr-') && k !== VERSION).map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;
  if (url.searchParams.has('fresh')) return; // the page's new-version check always asks the network
  if (req.mode === 'navigate') { e.respondWith(page(req)); return; }
  // real-game positions: always check the network (revalidating past the browser's HTTP cache), saved copy offline
  if (url.pathname.includes('/positions/')) {
    e.respondWith(caches.open(VERSION).then((cache) => fetch(req.url, { cache: 'no-cache' })
      .then((res) => { if (res.ok) cache.put(req, res.clone()); return res; })
      .catch(() => cache.match(req, { ignoreSearch: true }))));
    return;
  }
  e.respondWith(caches.open(VERSION).then(async (cache) => {
    const cached = await cache.match(req, { ignoreSearch: true });
    const fresh = fetch(req).then((res) => { if (res.ok) cache.put(req, res.clone()); return res; }).catch(() => cached);
    return cached || fresh;
  }));
});

// Network first for the page, falling back to the saved copy (also for ?go= shortcut links).
async function page(req) {
  const cache = await caches.open(VERSION);
  const net = fetch(req.url, { cache: 'no-cache', credentials: 'same-origin' })
    .then((res) => { if (res.ok) cache.put('./index.html', res.clone()); return res; });
  const saved = () => cache.match('./index.html').then((r) => r || cache.match('./'));
  try {
    return await Promise.race([net, new Promise((_, no) => setTimeout(() => no(new Error('slow')), PAGE_TIMEOUT))]);
  } catch {
    return (await saved()) || net;
  }
}
