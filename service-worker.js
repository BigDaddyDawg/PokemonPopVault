const CACHE_NAME = "poke-pop-vault-static-v19";
const CORE_ASSETS = [
  "./",
  "index.html",
  "styles.css",
  "app.js",
  "manifest.webmanifest",
  "icon.svg",
  "icon-192.png",
  "icon-512.png",
  "apple-touch-icon.png",
  "data/cards.json",
  "data/coming-soon.json",
  "data/dbz-cards.json",
  "data/dbz-coming-soon.json",
  "data/httyd-cards.json",
  "data/httyd-coming-soon.json",
  "data/dw-cards.json",
  "data/dw-coming-soon.json",
];

/** Network-first with offline fallback — keeps HTML/JS/JSON fresh after publishes. */
function networkFirst(request, fallbackUrl) {
  return fetch(request)
    .then((response) => {
      const copy = response.clone();
      caches.open(CACHE_NAME).then((cache) => cache.put(request, copy));
      return response;
    })
    .catch(() =>
      caches
        .match(request)
        .then((cached) => cached || (fallbackUrl ? caches.match(fallbackUrl) : undefined))
    );
}

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches
      .open(CACHE_NAME)
      .then((cache) => cache.addAll(CORE_ASSETS))
      .catch(() => undefined)
  );
  self.skipWaiting();
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) =>
        Promise.all(keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key)))
      )
      .then(() => self.clients.claim())
      .then(() => self.clients.matchAll({ type: "window" }))
      .then((clients) => {
        for (const client of clients) {
          client.postMessage({ type: "POKE_POP_VAULT_SW_UPDATED", cache: CACHE_NAME });
        }
      })
  );
});

self.addEventListener("fetch", (event) => {
  const url = new URL(event.request.url);
  if (url.origin !== location.origin || event.request.method !== "GET") return;

  const path = url.pathname;
  const isHtmlNav =
    event.request.mode === "navigate" ||
    path.endsWith("/") ||
    path.endsWith("/index.html");

  if (isHtmlNav) {
    event.respondWith(networkFirst(event.request, "index.html"));
    return;
  }

  if (
    path.endsWith("/cards.json") ||
    path.endsWith("/coming-soon.json") ||
    path.endsWith("/dbz-cards.json") ||
    path.endsWith("/dbz-coming-soon.json") ||
    path.endsWith("/httyd-cards.json") ||
    path.endsWith("/httyd-coming-soon.json") ||
    path.endsWith("/dw-cards.json") ||
    path.endsWith("/dw-coming-soon.json") ||
    path.endsWith("/app.js") ||
    path.endsWith("/styles.css") ||
    path.endsWith("/service-worker.js") ||
    path.endsWith("/manifest.webmanifest") ||
    path.endsWith("/icon.svg")
  ) {
    event.respondWith(networkFirst(event.request));
    return;
  }

  event.respondWith(networkFirst(event.request));
});
