# PWA Design Guidelines

## Smart Distribution E-Commerce Platform

**Document ID:** FED-PWA-018  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [PWA Overview](#1-pwa-overview)
2. [App Shell Architecture](#2-app-shell-architecture)
3. [Offline Experience](#3-offline-experience)
4. [Install Experience](#4-install-experience)
5. [Push Notifications](#5-push-notifications)
6. [Implementation](#6-implementation)

---

## 1. PWA Overview

### 1.1 PWA Benefits

| Feature | Benefit |
|---------|---------|
| **Installable** | Add to home screen like native app |
| **Offline Access** | Browse products without internet |
| **Push Notifications** | Re-engage users with offers |
| **Fast Loading** | Cached assets for instant loads |
| **Background Sync** | Complete actions when online |

### 1.2 PWA Requirements

```
Technical Requirements
├── HTTPS serving
├── Web App Manifest
├── Service Worker
├── Icons (multiple sizes)
├── Offline functionality
└── Responsive design
```

---

## 2. App Shell Architecture

### 2.1 App Shell Model

```
┌─────────────────────────────────────────────────────────────────┐
│                        APP SHELL                                │
│  (Cached, loads instantly)                                      │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                      HEADER                             │   │
│  │  [Logo]  [Search]  [Cart]  [Menu]                       │   │
│  └─────────────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                                                         │   │
│  │                    CONTENT AREA                         │   │
│  │              (Dynamic, fetched from network)            │   │
│  │                                                         │   │
│  │                                                         │   │
│  └─────────────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                      FOOTER                             │   │
│  │  [Links]  [Social]  [Contact]                           │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

### 2.2 Shell Components

```typescript
// app/layout.tsx
export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <head>
        {/* PWA Manifest */}
        <link rel="manifest" href="/manifest.json" />
        
        {/* Theme Color */}
        <meta name="theme-color" content="#0066CC" />
        
        {/* Apple Touch Icon */}
        <link rel="apple-touch-icon" href="/icons/icon-192x192.png" />
        
        {/* Viewport */}
        <meta name="viewport" content="width=device-width, initial-scale=1" />
      </head>
      <body>
        {/* App Shell - Always cached */}
        <AppShell>
          {/* Dynamic Content */}
          {children}
        </AppShell>
      </body>
    </html>
  );
}
```

---

## 3. Offline Experience

### 3.1 Offline Strategies

```typescript
// public/sw.js (Service Worker)
const CACHE_NAME = 'smart-distribution-v1';
const STATIC_ASSETS = [
  '/',
  '/offline.html',
  '/static/js/main.js',
  '/static/css/main.css',
  '/icons/icon-192x192.png',
];

// Install: Cache static assets
self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => {
      return cache.addAll(STATIC_ASSETS);
    })
  );
  self.skipWaiting();
});

// Fetch: Cache strategies
self.addEventListener('fetch', (event) => {
  const { request } = event;
  const url = new URL(request.url);

  // API calls: Network first, cache fallback
  if (url.pathname.startsWith('/api/')) {
    event.respondWith(networkFirst(request));
  }
  // Static assets: Cache first
  else if (isStaticAsset(request)) {
    event.respondWith(cacheFirst(request));
  }
  // Product images: Stale while revalidate
  else if (url.pathname.includes('/products/images/')) {
    event.respondWith(staleWhileRevalidate(request));
  }
  // Everything else: Network first
  else {
    event.respondWith(networkFirst(request));
  }
});

// Cache strategies
async function cacheFirst(request) {
  const cached = await caches.match(request);
  return cached || fetch(request);
}

async function networkFirst(request) {
  try {
    const networkResponse = await fetch(request);
    const cache = await caches.open(CACHE_NAME);
    cache.put(request, networkResponse.clone());
    return networkResponse;
  } catch (error) {
    const cached = await caches.match(request);
    if (cached) return cached;
    return caches.match('/offline.html');
  }
}

async function staleWhileRevalidate(request) {
  const cache = await caches.open(CACHE_NAME);
  const cached = await cache.match(request);
  
  const fetchPromise = fetch(request).then((networkResponse) => {
    cache.put(request, networkResponse.clone());
    return networkResponse;
  });
  
  return cached || fetchPromise;
}
```

### 3.2 Offline Pages

```typescript
// app/offline/page.tsx
export default function OfflinePage() {
  return (
    <div className="min-h-screen flex flex-col items-center justify-center p-4">
      <WifiOff className="h-16 w-16 text-gray-400 mb-4" />
      <h1 className="text-2xl font-bold mb-2">You're Offline</h1>
      <p className="text-gray-600 text-center mb-6">
        Don't worry! You can still browse your previously viewed products.
      </p>
      
      {/* Show cached products */}
      <CachedProducts />
      
      <Button onClick={() => window.location.reload()}>
        Try Again
      </Button>
    </div>
  );
}

// Cached products component
function CachedProducts() {
  const [products, setProducts] = useState<Product[]>([]);
  
  useEffect(() => {
    // Get cached products from IndexedDB
    getCachedProducts().then(setProducts);
  }, []);
  
  if (products.length === 0) return null;
  
  return (
    <div className="w-full max-w-md">
      <h2 className="font-semibold mb-3">Previously Viewed</h2>
      <div className="space-y-3">
        {products.map((product) => (
          <ProductCard key={product.id} product={product} />
        ))}
      </div>
    </div>
  );
}
```

### 3.3 Background Sync

```typescript
// lib/sync.ts
export async function syncCart() {
  if ('serviceWorker' in navigator && 'sync' in registration) {
    const registration = await navigator.serviceWorker.ready;
    await registration.sync.register('sync-cart');
  }
}

// Service Worker - Background Sync
self.addEventListener('sync', (event) => {
  if (event.tag === 'sync-cart') {
    event.waitUntil(syncCartWithServer());
  }
});

async function syncCartWithServer() {
  const cart = await getCartFromIndexedDB();
  
  try {
    await fetch('/api/cart/sync', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(cart),
    });
    await clearPendingCart();
  } catch (error) {
    // Will retry on next sync
    throw error;
  }
}
```

---

## 4. Install Experience

### 4.1 Web App Manifest

```json
// public/manifest.json
{
  "name": "Smart Distribution",
  "short_name": "SmartDist",
  "description": "Quality FMCG products for your family",
  "start_url": "/",
  "display": "standalone",
  "background_color": "#ffffff",
  "theme_color": "#0066CC",
  "orientation": "portrait",
  "scope": "/",
  "icons": [
    {
      "src": "/icons/icon-72x72.png",
      "sizes": "72x72",
      "type": "image/png",
      "purpose": "maskable any"
    },
    {
      "src": "/icons/icon-96x96.png",
      "sizes": "96x96",
      "type": "image/png",
      "purpose": "maskable any"
    },
    {
      "src": "/icons/icon-128x128.png",
      "sizes": "128x128",
      "type": "image/png",
      "purpose": "maskable any"
    },
    {
      "src": "/icons/icon-144x144.png",
      "sizes": "144x144",
      "type": "image/png",
      "purpose": "maskable any"
    },
    {
      "src": "/icons/icon-152x152.png",
      "sizes": "152x152",
      "type": "image/png",
      "purpose": "maskable any"
    },
    {
      "src": "/icons/icon-192x192.png",
      "sizes": "192x192",
      "type": "image/png",
      "purpose": "maskable any"
    },
    {
      "src": "/icons/icon-384x384.png",
      "sizes": "384x384",
      "type": "image/png",
      "purpose": "maskable any"
    },
    {
      "src": "/icons/icon-512x512.png",
      "sizes": "512x512",
      "type": "image/png",
      "purpose": "maskable any"
    }
  ],
  "categories": ["shopping", "lifestyle"],
  "lang": "en",
  "dir": "ltr"
}
```

### 4.2 Install Prompt

```typescript
// components/pwa/install-prompt.tsx
'use client';

import { useEffect, useState } from 'react';

export function InstallPrompt() {
  const [deferredPrompt, setDeferredPrompt] = useState<any>(null);
  const [showPrompt, setShowPrompt] = useState(false);

  useEffect(() => {
    const handler = (e: Event) => {
      e.preventDefault();
      setDeferredPrompt(e);
      setShowPrompt(true);
    };

    window.addEventListener('beforeinstallprompt', handler);
    return () => window.removeEventListener('beforeinstallprompt', handler);
  }, []);

  const handleInstall = async () => {
    if (!deferredPrompt) return;
    
    deferredPrompt.prompt();
    const { outcome } = await deferredPrompt.userChoice;
    
    if (outcome === 'accepted') {
      console.log('User installed PWA');
    }
    
    setDeferredPrompt(null);
    setShowPrompt(false);
  };

  if (!showPrompt) return null;

  return (
    <div className="fixed bottom-20 left-4 right-4 bg-white rounded-lg shadow-lg p-4 z-50">
      <div className="flex items-center justify-between">
        <div className="flex items-center">
          <img src="/icons/icon-72x72.png" alt="" className="w-12 h-12 rounded-lg" />
          <div className="ml-3">
            <p className="font-semibold">Install Smart Distribution</p>
            <p className="text-sm text-gray-600">Add to home screen for faster access</p>
          </div>
        </div>
        <div className="flex gap-2">
          <Button variant="ghost" onClick={() => setShowPrompt(false)}>
            Later
          </Button>
          <Button onClick={handleInstall}>
            Install
          </Button>
        </div>
      </div>
    </div>
  );
}
```

---

## 5. Push Notifications

### 5.1 Notification Permission

```typescript
// lib/notifications.ts
export async function requestNotificationPermission() {
  if (!('Notification' in window)) {
    return 'unsupported';
  }

  const permission = await Notification.requestPermission();
  return permission; // 'granted', 'denied', or 'default'
}

export async function subscribeToPushNotifications() {
  const registration = await navigator.serviceWorker.ready;
  
  const subscription = await registration.pushManager.subscribe({
    userVisibleOnly: true,
    applicationServerKey: urlBase64ToUint8Array(process.env.NEXT_PUBLIC_VAPID_PUBLIC_KEY!),
  });

  // Send subscription to server
  await fetch('/api/push/subscribe', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(subscription),
  });

  return subscription;
}
```

### 5.2 Push Notification Handling

```typescript
// public/sw.js - Push handling
self.addEventListener('push', (event) => {
  const data = event.data.json();
  
  const options = {
    body: data.body,
    icon: '/icons/icon-192x192.png',
    badge: '/icons/badge-72x72.png',
    image: data.image,
    data: data.data,
    actions: data.actions || [],
    requireInteraction: false,
  };

  event.waitUntil(
    self.registration.showNotification(data.title, options)
  );
});

// Notification click handling
self.addEventListener('notificationclick', (event) => {
  event.notification.close();

  const notificationData = event.notification.data;
  let url = '/';

  if (notificationData?.productId) {
    url = `/products/${notificationData.productId}`;
  } else if (notificationData?.orderId) {
    url = `/account/orders/${notificationData.orderId}`;
  }

  event.waitUntil(
    clients.openWindow(url)
  );
});
```

---

## 6. Implementation

### 6.1 PWA Configuration

```typescript
// next.config.js
const withPWA = require('next-pwa')({
  dest: 'public',
  register: true,
  skipWaiting: true,
  disable: process.env.NODE_ENV === 'development',
  runtimeCaching: [
    {
      urlPattern: /^https:\/\/api\.smartdistributionbd\.com\/.*/,
      handler: 'NetworkFirst',
      options: {
        cacheName: 'api-cache',
        expiration: {
          maxEntries: 100,
          maxAgeSeconds: 24 * 60 * 60, // 24 hours
        },
      },
    },
    {
      urlPattern: /\.(?:png|jpg|jpeg|svg|gif|webp)$/,
      handler: 'CacheFirst',
      options: {
        cacheName: 'image-cache',
        expiration: {
          maxEntries: 200,
          maxAgeSeconds: 7 * 24 * 60 * 60, // 7 days
        },
      },
    },
  ],
});

module.exports = withPWA({
  // Next.js config
});
```

### 6.2 PWA Checklist

```
PWA Implementation Checklist
├── Manifest
│   ├── Valid JSON format
│   ├── All required icons
│   ├── Correct theme colors
│   └── Proper start_url
├── Service Worker
│   ├── Registered successfully
│   ├── Caches static assets
│   ├── Handles offline requests
│   └── Implements background sync
├── Installability
│   ├── HTTPS served
│   ├── Install prompt works
│   ├── App launches standalone
│   └── Splash screen displays
├── Performance
│   ├── Lighthouse PWA score > 90
│   ├── Fast first paint
│   ├── Works offline
│   └── Responsive design
└── UX
    ├── Offline page designed
    ├── Background sync works
    ├── Push notifications (optional)
    └── Smooth app shell loading
```

---

## References

- [PWA Documentation](https://web.dev/progressive-web-apps/)
-[MDN PWA Guide](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps)
