# Cross-Platform Testing Guide
## Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | TST-019-CPTG |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | QA Lead |
| **Status** | Draft |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Platform Matrix](#2-platform-matrix)
3. [Cross-Platform Test Cases](#3-cross-platform-test-cases)
4. [Data Synchronization Testing](#4-data-synchronization-testing)
5. [User Experience Consistency](#5-user-experience-consistency)

---

## 1. Introduction

### 1.1 Purpose

This guide ensures consistent functionality and user experience across all platforms where customers interact with Smart Distribution.

### 1.2 Platforms Under Test

| Platform | Type | Priority |
|----------|------|----------|
| D2C Website | Web | P0 |
| Rokomari | Marketplace | P0 |
| Foodpanda | Quick Commerce | P0 |
| Othoba | Marketplace | P1 |
| Chaldal | Grocery | P1 |

---

## 2. Platform Matrix

### 2.1 Feature Parity

| Feature | D2C | Rokomari | Foodpanda | Othoba | Chaldal |
|---------|-----|----------|-----------|--------|---------|
| Product catalog | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Real-time pricing | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Stock availability | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Order placement | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Order tracking | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Returns | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Customer reviews | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Promotions | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |

---

## 3. Cross-Platform Test Cases

### 3.1 Inventory Synchronization

| Test ID | Scenario | Steps | Expected Result |
|---------|----------|-------|-----------------|
| CROSS-001 | Stock update propagates | 1. Update stock in ERP<br>2. Check all platforms | All platforms show updated stock within 15 min |
| CROSS-002 | Prevent oversell | 1. Last item in cart on D2C<br>2. Same time on Rokomari<br>3. Attempt checkout both | One succeeds, other shows out of stock |
| CROSS-003 | Price change sync | 1. Change price in ERP<br>2. Verify all platforms | Prices updated consistently |

### 3.2 Order Management

| Test ID | Scenario | Steps | Expected Result |
|---------|----------|-------|-----------------|
| CROSS-004 | Multi-channel orders | 1. Place orders on 2 platforms<br>2. Check admin dashboard | Both orders visible, properly attributed |
| CROSS-005 | Order status sync | 1. Mark order shipped<br>2. Check platform | Status updated on originating platform |
| CROSS-006 | Cancellation sync | 1. Cancel order on platform<br>2. Check ERP<br>3. Check inventory | Order cancelled, stock restored |

---

## 4. Data Synchronization Testing

### 4.1 Sync Timing

| Platform | Expected Sync Time | Max Acceptable |
|----------|-------------------|----------------|
| D2C Website | Real-time | 5 seconds |
| Foodpanda | 5 minutes | 10 minutes |
| Rokomari | 15 minutes | 30 minutes |
| Othoba | 15 minutes | 30 minutes |
| Chaldal | 15 minutes | 30 minutes |

---

## 5. User Experience Consistency

### 5.1 Brand Consistency

| Element | D2C | Marketplace | Notes |
|---------|-----|-------------|-------|
| Product images | ⬜ | ⬜ | Same images |
| Product descriptions | ⬜ | ⬜ | Consistent |
| Pricing | ⬜ | ⬜ | Platform-specific markup ok |
| Return policy | ⬜ | ⬜ | Platform-appropriate |

---

**End of Cross-Platform Testing Guide Document**
