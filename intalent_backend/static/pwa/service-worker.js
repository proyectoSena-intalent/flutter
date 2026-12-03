const CACHE_NAME = 'intalent-static-v1';

self.addEventListener('install', (event) => {
    self.skipWaiting();
});

self.addEventListener('activate', (event) => {
    event.waitUntil(
        (async () => {
            const cacheNames = await caches.keys();

            await Promise.all(
                cacheNames
                    .filter((name) => name.startsWith('intalent-static-') && name !== CACHE_NAME)
                    .map((name) => caches.delete(name))
            );

            await self.clients.claim();
        })()
    );
});

self.addEventListener('fetch', (event) => {
    const request = event.request;
    const url = new URL(request.url);

    // No interceptar formularios, páginas privadas, API ni otros sitios.
    if (
        request.method !== 'GET' ||
        url.origin !== self.location.origin ||
        !url.pathname.startsWith('/static/')
    ) {
        return;
    }

    event.respondWith(
        (async () => {
            const cache = await caches.open(CACHE_NAME);
            const cachedResponse = await cache.match(request);

            const networkResponse = fetch(request).then((response) => {
                if (response.ok && response.type === 'basic') {
                    cache.put(request, response.clone());
                }
                return response;
            });

            return cachedResponse || networkResponse;
        })()
    );
});