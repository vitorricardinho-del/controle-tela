// Guarda so a tela do controle, para o app abrir mesmo com o PC desligado.
// Nunca guarda /tv (leva o PIN) nem os comandos.
const CAIXA = 'controle-2', TELA = ['./', 'icone-192.png', 'manifest.webmanifest'].map(p => new URL(p, location.href).pathname);
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(CAIXA).then(c => c.addAll(TELA))); });
self.addEventListener('activate', e => e.waitUntil(caches.keys()
  .then(l => Promise.all(l.filter(n => n !== CAIXA).map(n => caches.delete(n)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin || !TELA.includes(u.pathname)) return;
  e.respondWith(fetch(e.request).then(r => {
    if (r.ok){ const copia = r.clone(); e.waitUntil(caches.open(CAIXA).then(c => c.put(u.pathname, copia))); }
    return r;
  }).catch(() => caches.match(u.pathname)));
});
