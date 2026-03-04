# Error Code Reference
## Smart Distribution D2C E-Commerce Platform

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | OPS-015-ECR |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Support Team - Smart Distribution Project |
| **Status** | Approved |
| **Classification** | Internal Use |

---

## Document Control

| Version | Date | Author | Changes | Approver |
|---------|------|--------|---------|----------|
| 0.1 | Feb 1, 2026 | Support Lead | Initial draft | - |
| 1.0 | Feb 8, 2026 | Support Lead | Complete reference | Pending |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [HTTP Status Codes](#2-http-status-codes)
3. [Odoo Error Codes](#3-odoo-error-codes)
4. [Database Error Codes](#4-database-error-codes)
5. [Payment Gateway Error Codes](#5-payment-gateway-error-codes)
6. [Integration Error Codes](#6-integration-error-codes)
7. [System Error Codes](#7-system-error-codes)
8. [Error Code Quick Lookup](#8-error-code-quick-lookup)

---

## 1. Introduction

### 1.1 Purpose

This document provides a comprehensive reference of error codes encountered in the Smart Distribution E-Commerce Platform, along with their meanings and recommended resolutions.

### 1.2 Error Code Format

| Prefix | System | Example |
|--------|--------|---------|
| HTTP | Web/HTTP | HTTP 404 |
| ODOO | Odoo ERP | ODOO-001 |
| PG | PostgreSQL | PG-53300 |
| PAY | Payment Gateway | PAY-SC-001 |
| INT | Integration | INT-RM-001 |
| SYS | System | SYS-001 |

---

## 2. HTTP Status Codes

### 2.1 Client Error Codes (4xx)

| Code | Name | Description | Common Causes | Resolution |
|------|------|-------------|---------------|------------|
| 400 | Bad Request | Malformed request syntax | Invalid parameters, malformed JSON | Check request format |
| 401 | Unauthorized | Authentication required | Missing/invalid token, expired session | Re-authenticate user |
| 403 | Forbidden | Access denied | Insufficient permissions | Check user access rights |
| 404 | Not Found | Resource doesn't exist | Wrong URL, deleted resource | Verify URL/resource |
| 408 | Request Timeout | Server timeout | Slow connection, heavy query | Retry request |
| 409 | Conflict | Resource conflict | Duplicate entry, concurrent edit | Resolve conflict |
| 422 | Unprocessable | Validation failed | Invalid data format | Check input validation |
| 429 | Too Many Requests | Rate limit exceeded | Too many API calls | Implement backoff |

### 2.2 Server Error Codes (5xx)

| Code | Name | Description | Common Causes | Resolution |
|------|------|-------------|---------------|------------|
| 500 | Internal Server Error | Generic server error | Application crash, unhandled exception | Check application logs |
| 502 | Bad Gateway | Invalid upstream response | Odoo down, nginx misconfig | Restart Odoo/nginx |
| 503 | Service Unavailable | Server temporarily unavailable | Maintenance, overload | Wait or scale up |
| 504 | Gateway Timeout | Upstream timeout | Slow query, Odoo busy | Optimize query |

### 2.3 HTTP Error Log Analysis

```bash
# Find most common errors
sudo awk '$9 >= 400 {print $9}' /var/log/nginx/access.log | sort | uniq -c | sort -rn

# Find specific error details
sudo grep " 500 " /var/log/nginx/access.log | tail -20

# Errors by IP
sudo awk '$9 >= 400 {print $1}' /var/log/nginx/access.log | sort | uniq -c | sort -rn | head -10
```

---

## 3. Odoo Error Codes

### 3.1 UserError Codes

| Code | Error Message | Cause | Resolution |
|------|---------------|-------|------------|
| ODOO-001 | "Record does not exist or has been deleted" | Trying to access deleted record | Verify record exists |
| ODOO-002 | "You cannot delete this record" | Delete constraint violation | Check related records |
| ODOO-003 | "Invalid field value" | Validation failed | Check field requirements |
| ODOO-004 | "Access Denied" | Insufficient permissions | Grant appropriate access |
| ODOO-005 | "Concurrent update error" | Record modified by another user | Refresh and retry |
| ODOO-006 | "No default warehouse defined" | Missing configuration | Set default warehouse |
| ODOO-007 | "Insufficient stock" | Not enough inventory | Update stock or backorder |
| ODOO-008 | "Invoice address required" | Missing customer info | Add invoice address |
| ODOO-009 | "Payment method not configured" | Missing payment config | Configure payment acquirer |
| ODOO-010 | "Email template not found" | Missing email template | Create or restore template |

### 3.2 ValidationError Codes

| Code | Error Message | Cause | Resolution |
|------|---------------|-------|------------|
| ODOO-101 | "The following fields are invalid" | Missing required fields | Fill all required fields |
| ODOO-102 | "Reference must be unique" | Duplicate reference number | Use unique reference |
| ODOO-103 | "Date must be in the future" | Invalid date entered | Correct the date |
| ODOO-104 | "Amount must be positive" | Negative amount entered | Enter positive amount |
| ODOO-105 | "Email format invalid" | Invalid email syntax | Correct email format |
| ODOO-106 | "Phone number invalid" | Invalid phone format | Use correct format (+880...) |

### 3.3 Technical Error Codes

| Code | Error Message | Cause | Resolution |
|------|---------------|-------|------------|
| ODOO-201 | "XML-RPC Fault" | API communication error | Check API credentials |
| ODOO-202 | "QWeb template not found" | Missing view/template | Restore or create template |
| ODOO-203 | "Module not installed" | Required module missing | Install module |
| ODOO-204 | "Cron job failed" | Scheduled task error | Check cron configuration |
| ODOO-205 | "CacheMiss" | Cache retrieval failed | Refresh cache |
| ODOO-206 | "SessionExpired" | User session timeout | Re-login user |
| ODOO-207 | " werkzeug: Error" | HTTP server error | Restart Odoo service |

---

## 4. Database Error Codes

### 4.1 PostgreSQL Error Codes

| Code | SQLState | Description | Resolution |
|------|----------|-------------|------------|
| PG-28000 | 28000 | Invalid authorization | Check credentials |
| PG-28P01 | 28P01 | Invalid password | Reset password |
| PG-3D000 | 3D000 | Database does not exist | Create database |
| PG-42P01 | 42P01 | Table does not exist | Restore table or migration |
| PG-42501 | 42501 | Insufficient privilege | Grant permissions |
| PG-53300 | 53300 | Too many connections | Increase max_connections |
| PG-53400 | 53400 | Configuration limit exceeded | Adjust configuration |
| PG-55006 | 55006 | Object in use | Wait or terminate connections |
| PG-57014 | 57014 | Query canceled | Optimize query |
| PG-40001 | 40001 | Serialization failure | Retry transaction |

### 4.2 Connection Errors

| Error | Description | Resolution |
|-------|-------------|------------|
| connection refused | PostgreSQL not running | Start PostgreSQL service |
| connection timeout | Network/firewall issue | Check connectivity |
| SSL connection error | Certificate issue | Verify SSL configuration |
| FATAL: database is starting up | Recovery in progress | Wait for recovery |

### 4.3 Lock and Timeout Errors

| Error | Description | Resolution |
|-------|-------------|------------|
| deadlock detected | Circular lock dependency | Retry transaction |
| lock timeout | Waiting too long for lock | Optimize transaction |
| statement timeout | Query too long | Add indexes or optimize |
| idle in transaction | Forgotten transaction | Kill idle transaction |

---

## 5. Payment Gateway Error Codes

### 5.1 SSLCommerz Error Codes

| Code | Status | Description | Resolution |
|------|--------|-------------|------------|
| PAY-SC-001 | INVALID_STORE | Store ID invalid | Check store configuration |
| PAY-SC-002 | INVALID_TRANSACTION | Transaction not found | Verify transaction ID |
| PAY-SC-003 | VALIDATION_ERROR | Parameter validation failed | Check all required fields |
| PAY-SC-004 | CURRENCY_NOT_SUPPORTED | Currency not allowed | Use supported currency (BDT) |
| PAY-SC-005 | AMOUNT_MISMATCH | Amount validation failed | Verify amount matches |
| PAY-SC-006 | SESSION_EXPIRED | Payment session expired | Restart payment process |
| PAY-SC-007 | INSUFFICIENT_BALANCE | Customer has insufficient funds | Request alternative payment |
| PAY-SC-008 | CANCELLED | Transaction cancelled by user | Retry or offer alternatives |
| PAY-SC-009 | FAILED | Transaction failed | Check gateway status |
| PAY-SC-010 | PENDING | Transaction pending | Wait or check status |
| PAY-SC-200 | SUCCESS | Transaction successful | Process order |

### 5.2 bKash Error Codes

| Code | Description | Resolution |
|------|-------------|------------|
| PAY-BK-001 | Invalid API credentials | Update API keys |
| PAY-BK-002 | Invalid merchant info | Check merchant configuration |
| PAY-BK-003 | Transaction limit exceeded | Wait or use different method |
| PAY-BK-004 | Number not registered | Verify bKash number |
| PAY-BK-005 | PIN verification failed | Request correct PIN |
| PAY-BK-006 | Transaction timed out | Retry transaction |
| PAY-BK-007 | Duplicate transaction | Check for existing transaction |
| PAY-BK-200 | Success | Process order |

### 5.3 Nagad Error Codes

| Code | Description | Resolution |
|------|-------------|------------|
| PAY-NG-001 | Invalid merchant | Check merchant ID |
| PAY-NG-002 | Order ID exists | Use unique order ID |
| PAY-NG-003 | Invalid amount | Check amount format |
| PAY-NG-004 | Transaction failed | Check Nagad status |
| PAY-NG-200 | Success | Process order |

---

## 6. Integration Error Codes

### 6.1 Marketplace Integration Errors

| Code | Source | Description | Resolution |
|------|--------|-------------|------------|
| INT-RM-001 | Rokomari | API authentication failed | Refresh API token |
| INT-RM-002 | Rokomari | Product not found | Sync product catalog |
| INT-RM-003 | Rokomari | Rate limit exceeded | Implement backoff |
| INT-FP-001 | Foodpanda | Store offline | Check store status |
| INT-FP-002 | Foodpanda | Item unavailable | Update inventory |
| INT-OT-001 | Othoba | Authentication error | Update credentials |
| INT-CH-001 | Chaldal | Sync failed | Retry sync |

### 6.2 Courier Integration Errors

| Code | Courier | Description | Resolution |
|------|---------|-------------|------------|
| INT-PT-001 | Pathao | Invalid API key | Update API key |
| INT-PT-002 | Pathao | Zone not serviceable | Check delivery address |
| INT-PT-003 | Pathao | Weight limit exceeded | Split shipment |
| INT-RD-001 | Redx | Store not configured | Configure store |
| INT-RD-002 | Redx | Phone invalid | Verify phone format |

### 6.3 API Error Codes

| Code | Description | HTTP Status | Resolution |
|------|-------------|-------------|------------|
| API-001 | Invalid API key | 401 | Provide valid API key |
| API-002 | Rate limit exceeded | 429 | Reduce request rate |
| API-003 | Invalid request format | 400 | Fix request format |
| API-004 | Resource not found | 404 | Check resource ID |
| API-005 | Server error | 500 | Retry or contact support |
| API-006 | Service unavailable | 503 | Retry later |

---

## 7. System Error Codes

### 7.1 Linux System Errors

| Code | Error | Description | Resolution |
|------|-------|-------------|------------|
| SYS-001 | ENOSPC | No space left on device | Free up disk space |
| SYS-002 | ENOMEM | Out of memory | Free memory or add RAM |
| SYS-003 | EACCES | Permission denied | Check file permissions |
| SYS-004 | ECONNREFUSED | Connection refused | Start service |
| SYS-005 | ETIMEDOUT | Connection timed out | Check network |
| SYS-006 | ECONNRESET | Connection reset | Retry connection |
| SYS-007 | EMFILE | Too many open files | Increase ulimit |
| SYS-008 | EPIPE | Broken pipe | Handle disconnection |

### 7.2 Application Server Errors

| Code | Error | Description | Resolution |
|------|-------|-------------|------------|
| SYS-101 | Worker timeout | Worker process hung | Restart worker |
| SYS-102 | Memory limit | Worker exceeded limit | Increase limit or optimize |
| SYS-103 | Thread error | Thread creation failed | Reduce workers |
| SYS-104 | Import error | Module import failed | Install missing module |

### 7.3 Network Errors

| Code | Error | Description | Resolution |
|------|-------|-------------|------------|
| NET-001 | DNS resolution failed | Cannot resolve hostname | Check DNS settings |
| NET-002 | Connection timeout | Cannot connect to server | Check firewall/routing |
| NET-003 | SSL handshake failed | TLS/SSL error | Check certificates |
| NET-004 | Proxy error | Proxy connection failed | Check proxy settings |

---

## 8. Error Code Quick Lookup

### 8.1 By System

| System | Code Range |
|--------|------------|
| HTTP | 100-599 |
| Odoo | ODOO-001 to ODOO-999 |
| PostgreSQL | PG-xxxxx |
| SSLCommerz | PAY-SC-xxx |
| bKash | PAY-BK-xxx |
| Nagad | PAY-NG-xxx |
| Integrations | INT-XX-xxx |
| System | SYS-xxx |

### 8.2 By Severity

| Severity | Codes | Action |
|----------|-------|--------|
| Critical | 500, ODOO-201, PG-28000 | Immediate escalation |
| High | 502, 503, ODOO-001, PAY-*-001 | Respond within 1 hour |
| Medium | 400, 404, ODOO-101 | Respond within 4 hours |
| Low | 401, 403, ODOO-002 | Standard support |

### 8.3 Error Search Commands

```bash
# Search for specific error in logs
sudo grep "ODOO-001" /var/log/odoo/odoo.log

# Search for all payment errors
sudo grep -E "PAY-(SC|BK|NG)-" /var/log/odoo/odoo.log

# Search for database errors
sudo grep "ERROR.*pg-" /var/log/odoo/odoo.log

# Count errors by type
sudo grep -oE "ODOO-[0-9]+|PAY-[A-Z]+-[0-9]+|PG-[0-9]+" /var/log/odoo/odoo.log | sort | uniq -c | sort -rn
```

### 8.4 Error Notification Template

```
ERROR NOTIFICATION
==================

Error Code: [CODE]
Timestamp: [TIME]
Severity: [CRITICAL/HIGH/MEDIUM/LOW]

Description:
[Brief description of error]

Affected System:
[System/component name]

User Impact:
[Description of user impact]

Resolution Steps:
1. [Step 1]
2. [Step 2]
3. [Step 3]

Status: [OPEN/IN PROGRESS/RESOLVED]
Assigned To: [Name]
```

---

**Document Owner:** Support Team  
**Next Review Date:** May 8, 2026

---
*End of Error Code Reference*
