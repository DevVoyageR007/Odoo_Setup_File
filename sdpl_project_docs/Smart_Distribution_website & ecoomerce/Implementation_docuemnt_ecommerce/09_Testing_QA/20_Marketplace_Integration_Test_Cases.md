# Marketplace Integration Test Cases
## Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | TST-020-MITC |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | QA Engineer |
| **Status** | Draft |

---

## Table of Contents

1. [Foodpanda Integration](#1-foodpanda-integration)
2. [Rokomari Integration](#2-rokomari-integration)
3. [Othoba Integration](#3-othoba-integration)
4. [Common Integration Tests](#4-common-integration-tests)

---

## 1. Foodpanda Integration

### 1.1 Webhook Order Import

| Test ID | Test Case | Steps | Expected Result |
|---------|-----------|-------|-----------------|
| FP-001 | New order webhook | Send order.created webhook | Order created in ERP, confirmed response |
| FP-002 | Webhook signature validation | Send with invalid signature | 401 Unauthorized |
| FP-003 | Duplicate order handling | Send same webhook twice | Second request idempotent, no duplicate |
| FP-004 | Webhook retry | Send, fail first, retry | Retry processed successfully |
| FP-005 | Large order | Webhook with 20+ items | All items imported correctly |

### 1.2 Menu/Product Sync

| Test ID | Test Case | Steps | Expected Result |
|---------|-----------|-------|-----------------|
| FP-006 | Product availability sync | Change availability in ERP | Updated in Foodpanda within 5 min |
| FP-007 | Price sync | Change price in ERP | Price updated in Foodpanda |
| FP-008 | Out of stock sync | Set stock to 0 | Product marked unavailable |

### 1.3 Order Status Update

| Test ID | Test Case | Steps | Expected Result |
|---------|-----------|-------|-----------------|
| FP-009 | Confirm order | Confirm in ERP | Status pushed to Foodpanda |
| FP-010 | Mark ready | Mark ready for pickup | Status updated |
| FP-011 | Add tracking | Add courier tracking | Tracking sent to Foodpanda |

---

## 2. Rokomari Integration

### 2.1 Order Polling

| Test ID | Test Case | Steps | Expected Result |
|---------|-----------|-------|-----------------|
| ROK-001 | Poll new orders | Run polling job | New orders imported |
| ROK-002 | No new orders | Poll when no orders | No error, empty result handled |
| ROK-003 | API error | Simulate API error | Error logged, retry scheduled |
| ROK-004 | Rate limiting | Hit rate limit | Backoff and retry |

### 2.2 Stock Update

| Test ID | Test Case | Steps | Expected Result |
|---------|-----------|-------|-----------------|
| ROK-005 | Update single product stock | Stock change | Pushed to Rokomari |
| ROK-006 | Bulk stock update | Multiple products | Batch update successful |
| ROK-007 | Failed stock update | API error | Queued for retry |

---

## 3. Othoba Integration

| Test ID | Test Case | Steps | Expected Result |
|---------|-----------|-------|-----------------|
| OTH-001 | Order import | New order in Othoba | Imported to ERP |
| OTH-002 | Customer matching | Order from existing customer | Matched by phone |
| OTH-003 | New customer | Order from new customer | Customer created |
| OTH-004 | Status sync | Update order status | Synced to Othoba |

---

## 4. Common Integration Tests

### 4.1 Error Handling

| Test ID | Test Case | Expected Result |
|---------|-----------|-----------------|
| INT-001 | API timeout | Retry with exponential backoff |
| INT-002 | Invalid response format | Log error, alert admin |
| INT-003 | Authentication failure | Refresh token, retry |
| INT-004 | Network unreachable | Queue for later processing |

### 4.2 Data Integrity

| Test ID | Test Case | Expected Result |
|---------|-----------|-----------------|
| INT-005 | Product mapping | Correct product linked |
| INT-006 | Price calculation | Platform markup applied |
| INT-007 | Tax calculation | VAT calculated correctly |
| INT-008 | Shipping cost | Platform-specific shipping |

---

**End of Marketplace Integration Test Cases Document**
