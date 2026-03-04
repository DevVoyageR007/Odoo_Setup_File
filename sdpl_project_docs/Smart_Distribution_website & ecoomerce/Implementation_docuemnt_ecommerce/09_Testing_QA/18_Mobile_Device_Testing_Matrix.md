# Mobile Device Testing Matrix
## Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | TST-018-MDTM |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | QA Engineer |
| **Status** | Draft |

---

## Table of Contents

1. [Device Matrix](#1-device-matrix)
2. [OS Version Testing](#2-os-version-testing)
3. [Hardware Testing](#3-hardware-testing)
4. [Network Condition Testing](#4-network-condition-testing)
5. [App-like Experience Testing](#5-app-like-experience-testing)

---

## 1. Device Matrix

### 1.1 iOS Devices

| Device | Screen Size | Resolution | OS Priority |
|--------|-------------|------------|-------------|
| iPhone 14 Pro Max | 6.7" | 2796x1290 | P0 |
| iPhone 14 | 6.1" | 2532x1170 | P0 |
| iPhone 13 | 6.1" | 2532x1170 | P0 |
| iPhone 12 Mini | 5.4" | 2340x1080 | P1 |
| iPhone SE (3rd) | 4.7" | 1334x750 | P1 |
| iPad Pro 12.9" | 12.9" | 2732x2048 | P2 |
| iPad Air | 10.9" | 2360x1640 | P2 |

### 1.2 Android Devices

| Device | Screen Size | Resolution | OS Priority |
|--------|-------------|------------|-------------|
| Samsung S23 Ultra | 6.8" | 3088x1440 | P0 |
| Samsung S23 | 6.1" | 2340x1080 | P0 |
| Pixel 7 Pro | 6.7" | 3120x1440 | P0 |
| Pixel 7 | 6.3" | 2400x1080 | P1 |
| Xiaomi Redmi Note 12 | 6.67" | 2400x1080 | P1 |
| Samsung A54 | 6.4" | 2340x1080 | P1 |
| Realme C55 | 6.72" | 2400x1080 | P2 |

---

## 2. OS Version Testing

### 2.1 iOS Versions

| Version | Market Share | Priority | Test Focus |
|---------|--------------|----------|------------|
| iOS 17.x | 60% | P0 | Full testing |
| iOS 16.x | 30% | P0 | Regression |
| iOS 15.x | 8% | P1 | Smoke tests |
| iOS 14.x | 2% | P2 | Critical only |

### 2.2 Android Versions

| Version | Market Share (BD) | Priority | Test Focus |
|---------|-------------------|----------|------------|
| Android 14 | 15% | P0 | Full testing |
| Android 13 | 25% | P0 | Full testing |
| Android 12 | 20% | P0 | Regression |
| Android 11 | 18% | P1 | Regression |
| Android 10 | 12% | P1 | Smoke tests |
| Android 9 | 8% | P2 | Critical only |
| Android 8 | 2% | P3 | Spot check |

---

## 3. Hardware Testing

### 3.1 Touch & Gestures

| Test Case | Description | Devices |
|-----------|-------------|---------|
| Touch targets | 44x44px minimum | All |
| Tap accuracy | Precise touch registration | All |
| Swipe gestures | Carousel, lists | All |
| Pull to refresh | List refresh | All |
| Pinch to zoom | Product images | All |
| Double tap | Zoom in/out | All |
| Long press | Context menu | All |
| Edge swipes | Navigation | All |

### 3.2 Device Features

| Feature | iOS | Android | Test |
|---------|-----|---------|------|
| Camera | ⬜ | ⬜ | Upload product photo |
| GPS | ⬜ | ⬜ | Delivery location |
| Accelerometer | ⬜ | ⬜ | Shake to refresh |
| Vibration | ⬜ | ⬜ | Haptic feedback |
| Biometric | ⬜ | ⬜ | Login authentication |
| Push notifications | ⬜ | ⬜ | Order updates |
| Offline mode | ⬜ | ⬜ | PWA caching |

### 3.3 Display Adaptations

| Test Case | iPhone | Android | Tablet |
|-----------|--------|---------|--------|
| Notch/Dynamic Island handling | ⬜ | - | - |
| Home indicator (gesture bar) | ⬜ | ⬜ | ⬜ |
| Status bar height | ⬜ | ⬜ | ⬜ |
| Safe area insets | ⬜ | ⬜ | ⬜ |
| Landscape orientation | ⬜ | ⬜ | ⬜ |
| Split screen (tablet) | - | - | ⬜ |
| Foldable devices | - | ⬜ | - |

---

## 4. Network Condition Testing

### 4.1 Network Profiles (Bangladesh Context)

| Profile | Speed | Latency | Packet Loss | Use Case |
|---------|-------|---------|-------------|----------|
| 4G Excellent | 20 Mbps | 30ms | 0% | Urban areas |
| 4G Good | 10 Mbps | 50ms | 1% | Suburban |
| 4G Fair | 5 Mbps | 100ms | 2% | Edge coverage |
| 3G Good | 2 Mbps | 150ms | 3% | Rural areas |
| 3G Fair | 1 Mbps | 300ms | 5% | Remote areas |
| 2G | 256 Kbps | 600ms | 10% | Emergency |

### 4.2 Network Test Scenarios

| Scenario | Network | Expected Behavior |
|----------|---------|-------------------|
| Slow 3G page load | 1 Mbps | <5s first paint |
| Intermittent connection | Variable | Retry mechanism |
| Offline browsing | None | Cached content works |
| Large image on slow | 3G | Progressive loading |
| Payment on slow | 3G | Timeout handling |
| Form submission retry | Intermittent | Auto-retry 3x |

---

## 5. App-like Experience Testing

### 5.1 PWA Features

| Feature | iOS Safari | Android Chrome | Test |
|---------|------------|----------------|------|
| Add to Home Screen | ⬜ | ⬜ | Prompt/manual |
| Offline functionality | ⬜ | ⬜ | Airplane mode |
| Background sync | ⬜ | ⬜ | Queue actions |
| Push notifications | ⬜ | ⬜ | Order updates |
| App shell | ⬜ | ⬜ | Fast load |
| Splash screen | ⬜ | ⬜ | Manifest |
| Icons | ⬜ | ⬜ | All sizes |

### 5.2 Performance Targets (Mobile)

| Metric | Target | Measurement |
|--------|--------|-------------|
| First Contentful Paint | <1.8s | Lighthouse |
| Largest Contentful Paint | <2.5s | Lighthouse |
| Time to Interactive | <3.5s | Lighthouse |
| Total Blocking Time | <200ms | Lighthouse |
| Cumulative Layout Shift | <0.1 | Lighthouse |

---

**End of Mobile Device Testing Matrix Document**
