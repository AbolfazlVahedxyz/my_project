/* Widgetool service worker: network-first for fresh UI, offline shell as fallback. */
const CACHE = "widgetool-v7";
const SHELL = [
  "/", "/index.html", "/fonts.css", "/style.css", "/app.js", "/api-config.js", "/quests.js",
  "/manifest.webmanifest", "/icon.svg", "/icon-192.png", "/icon-512.png",
  "/assets/mascot.svg", "/assets/poop.svg", "/assets/fart.svg", "/assets/water.svg", "/assets/pet.svg",
  "/assets/NotoColorEmoji-colr.woff2", "/assets/NotoColorEmoji-svg.woff2",
  "/assets/Vazirmatn-arabic-400.woff2", "/assets/Vazirmatn-arabic-700.woff2",
  "/assets/Vazirmatn-latin-400.woff2", "/assets/Vazirmatn-latin-700.woff2"
];

self.addEventListener("install", event => {
  event.waitUntil(caches.open(CACHE).then(cache => cache.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", event => {
  event.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(key => key !== CACHE).map(key => caches.delete(key))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", event => {
  const request = event.request;
  if (request.method !== "GET") return;
  const url = new URL(request.url);
  if (url.origin !== self.location.origin || url.pathname.startsWith("/api/")) return;

  event.respondWith((async () => {
    try {
      const response = await fetch(request);
      if (response.ok) {
        const copy = response.clone();
        caches.open(CACHE).then(cache => cache.put(request, copy));
      }
      return response;
    } catch {
      const cached = await caches.match(request);
      if (cached) return cached;
      if (request.mode === "navigate") {
        const shell = await caches.match("/index.html");
        if (shell) return shell;
      }
      return new Response("Offline", { status: 503, headers: { "Content-Type": "text/plain; charset=utf-8" } });
    }
  })());
});
