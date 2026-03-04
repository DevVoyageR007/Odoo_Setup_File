# Network Topology Diagram

**Document ID:** SD-010  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

## 1. Network Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                              NETWORK ARCHITECTURE                                           │
│                        Smart Distribution E-Commerce                                        │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

                                    INTERNET
                                       │
                                       ▼
                            ┌─────────────────────┐
                            │   CLOUDFLARE        │
                            │   (CDN + WAF)       │
                            │   104.16.x.x/20     │
                            └──────────┬──────────┘
                                       │
                    ┌──────────────────┼──────────────────┐
                    │                  │                  │
                    ▼                  ▼                  ▼
            ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
            │   DNS A     │    │   DNS AAAA  │    │  DNS CNAME  │
            │  (IPv4)     │    │   (IPv6)    │    │  (Failover) │
            └──────┬──────┘    └──────┬──────┘    └──────┬──────┘
                   │                  │                  │
                   └──────────────────┼──────────────────┘
                                      │
                                      ▼
                         ┌──────────────────────┐
                         │  AWS/DigitalOcean    │
                         │  VPC: 10.0.0.0/16    │
                         │  Region: ap-south-1  │
                         └──────────┬───────────┘
                                    │
           ┌────────────────────────┼────────────────────────┐
           │                        │                        │
           ▼                        ▼                        ▼
┌──────────────────────┐  ┌──────────────────────┐  ┌──────────────────────┐
│  PUBLIC SUBNET       │  │  PUBLIC SUBNET       │  │  PUBLIC SUBNET       │
│  10.0.1.0/24         │  │  10.0.2.0/24         │  │  10.0.3.0/24         │
│  Zone A              │  │  Zone B              │  │  Zone C              │
│                      │  │                      │  │                      │
│ ┌──────────────────┐ │  │ ┌──────────────────┐ │  │ ┌──────────────────┐ │
│ │ NAT Gateway      │ │  │ │ NAT Gateway      │ │  │ │ NAT Gateway      │ │
│ │ 10.0.1.254       │ │  │ │ 10.0.2.254       │ │  │ │ 10.0.3.254       │ │
│ └──────────────────┘ │  │ └──────────────────┘ │  │ └──────────────────┘ │
│                      │  │                      │  │                      │
│ ┌──────────────────┐ │  │ ┌──────────────────┐ │  │ ┌──────────────────┐ │
│ │ Load Balancer    │ │  │ │ Load Balancer    │ │  │ │ Load Balancer    │ │
│ │ (Nginx)          │ │  │ │ (Nginx)          │ │  │ │ (Nginx)          │ │
│ │ 10.0.1.10        │ │  │ │ 10.0.2.10        │ │  │ │ 10.0.3.10        │ │
│ └──────────────────┘ │  │ └──────────────────┘ │  │ └──────────────────┘ │
└──────────────────────┘  └──────────────────────┘  └──────────────────────┘
           │                        │                        │
           └────────────────────────┼────────────────────────┘
                                    │
           ┌────────────────────────┼────────────────────────┐
           │                        │                        │
           ▼                        ▼                        ▼
┌──────────────────────┐  ┌──────────────────────┐  ┌──────────────────────┐
│  PRIVATE SUBNET      │  │  PRIVATE SUBNET      │  │  PRIVATE SUBNET      │
│  10.0.10.0/24        │  │  10.0.20.0/24        │  │  10.0.30.0/24        │
│  (Application)       │  │  (Application)       │  │  (Application)       │
│                      │  │                      │  │                      │
│ ┌──────────────────┐ │  │ ┌──────────────────┐ │  │ ┌──────────────────┐ │
│ │ Kubernetes Node  │ │  │ │ Kubernetes Node  │ │  │ │ Kubernetes Node  │ │
│ │ 10.0.10.11       │ │  │ │ 10.0.20.11       │ │  │ │ 10.0.30.11       │ │
│ └──────────────────┘ │  │ └──────────────────┘ │  │ └──────────────────┘ │
│ ┌──────────────────┐ │  │ ┌──────────────────┐ │  │ ┌──────────────────┐ │
│ │ Kubernetes Node  │ │  │ │ Kubernetes Node  │ │  │ │ Kubernetes Node  │ │
│ │ 10.0.10.12       │ │  │ │ 10.0.20.12       │ │  │ │ 10.0.30.12       │ │
│ └──────────────────┘ │  │ └──────────────────┘ │  │ └──────────────────┘ │
└──────────────────────┘  └──────────────────────┘  └──────────────────────┘
           │                        │                        │
           └────────────────────────┼────────────────────────┘
                                    │
           ┌────────────────────────┼────────────────────────┐
           │                        │                        │
           ▼                        ▼                        ▼
┌──────────────────────┐  ┌──────────────────────┐  ┌──────────────────────┐
│  DATABASE SUBNET     │  │  DATABASE SUBNET     │  │  CACHE SUBNET        │
│  10.0.100.0/24       │  │  10.0.101.0/24       │  │  10.0.200.0/24       │
│                      │  │                      │  │                      │
│ ┌──────────────────┐ │  │ ┌──────────────────┐ │  │ ┌──────────────────┐ │
│ │ PostgreSQL       │ │  │ │ PostgreSQL       │  │ │ │ Redis Master     │ │
│ │ Primary          │ │  │ │ Replica          │  │ │ │ 10.0.200.10      │ │
│ │ 10.0.100.10      │ │  │ │ 10.0.101.10      │  │ │ └──────────────────┘ │
│ └──────────────────┘ │  │ └──────────────────┘ │  │ ┌──────────────────┐ │
│                      │  │                      │  │ │ Redis Slave      │ │
│                      │  │                      │  │ │ 10.0.200.11      │ │
│                      │  │                      │  │ └──────────────────┘ │
└──────────────────────┘  └──────────────────────┘  └──────────────────────┘
```

## 2. Security Groups

### 2.1 Load Balancer Security Group

| Type | Protocol | Port Range | Source | Description |
|------|----------|------------|--------|-------------|
| Inbound | TCP | 80 | 0.0.0.0/0 | HTTP |
| Inbound | TCP | 443 | 0.0.0.0/0 | HTTPS |
| Outbound | All | All | 10.0.0.0/16 | VPC Internal |

### 2.2 Application Security Group

| Type | Protocol | Port Range | Source | Description |
|------|----------|------------|--------|-------------|
| Inbound | TCP | 3000 | Load Balancer SG | Next.js App |
| Inbound | TCP | 8069 | Load Balancer SG | Odoo Backend |
| Inbound | TCP | 22 | Bastion Host SG | SSH Access |
| Outbound | All | All | 0.0.0.0/0 | Internet Access |

### 2.3 Database Security Group

| Type | Protocol | Port Range | Source | Description |
|------|----------|------------|--------|-------------|
| Inbound | TCP | 5432 | Application SG | PostgreSQL |
| Inbound | TCP | 6379 | Application SG | Redis |
| Outbound | None | None | None | No outbound |

## 3. Firewall Rules

```bash
# iptables rules for application servers

# Allow established connections
iptables -A INPUT -m state --state ESTABLISHED,RELATED -j ACCEPT

# Allow loopback
iptables -A INPUT -i lo -j ACCEPT

# Allow SSH (from bastion only)
iptables -A INPUT -p tcp -s 10.0.5.0/24 --dport 22 -j ACCEPT

# Allow HTTP/HTTPS
iptables -A INPUT -p tcp --dport 80 -j ACCEPT
iptables -A INPUT -p tcp --dport 443 -j ACCEPT

# Allow application ports from load balancer
iptables -A INPUT -p tcp -s 10.0.1.0/24 --dport 3000 -j ACCEPT
iptables -A INPUT -p tcp -s 10.0.1.0/24 --dport 8069 -j ACCEPT

# Drop everything else
iptables -A INPUT -j DROP
```

## 4. VPN Access

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                              VPN ACCESS ARCHITECTURE                                        │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

    REMOTE USER              INTERNET              VPN SERVER              VPC
         │                      │                      │                    │
         │  1. VPN Connection   │                      │                    │
         │─────────────────────▶│                      │                    │
         │                      │  2. Auth + Tunnel    │                    │
         │                      │─────────────────────▶│                    │
         │                      │                      │                    │
         │◀─────────────────────│  3. VPN IP Assigned  │                    │
         │    (10.0.250.x)      │                      │                    │
         │                      │                      │                    │
         │                                             │  4. Route to       │
         │                                             │     Private Subnet │
         │                                             │                    │
         │  5. Access Internal Resources                                  │
         │────────────────────────────────────────────│───────────────────▶│
         │                                             │                    │
```

## 5. Appendix

### 5.1 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Implementation Team | Initial document |

---
*End of Network Topology Diagram*
