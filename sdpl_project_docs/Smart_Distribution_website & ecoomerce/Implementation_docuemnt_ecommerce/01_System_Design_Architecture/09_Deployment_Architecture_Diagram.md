# Deployment Architecture Diagram

**Document ID:** SD-009  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

## 1. Executive Summary

This document defines the deployment architecture for the Smart Distribution E-Commerce platform, covering production, staging, and development environments. It details the infrastructure topology, container orchestration, CI/CD pipelines, and operational procedures.

## 2. Deployment Topology

### 2.1 Production Environment

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                              PRODUCTION ENVIRONMENT                                         │
│                                   (Multi-AZ Deployment)                                     │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

                                    CLOUDFLARE CDN
                                          │
                    ┌─────────────────────┼─────────────────────┐
                    │                     │                     │
                    ▼                     ▼                     ▼
           ┌──────────────┐      ┌──────────────┐      ┌──────────────┐
           │   Zone A     │      │   Zone B     │      │   Zone C     │
           │  (Primary)   │      │ (Secondary)  │      │  (Backup)    │
           └──────┬───────┘      └──────┬───────┘      └──────┬───────┘
                  │                     │                     │
           ┌──────┴─────────────────────┴─────────────────────┴──────┐
           │                    LOAD BALANCER                        │
           │                      (HAProxy)                          │
           └─────────────────────────┬───────────────────────────────┘
                                     │
           ┌─────────────────────────┼─────────────────────────┐
           │                         │                         │
           ▼                         ▼                         ▼
┌─────────────────────┐   ┌─────────────────────┐   ┌─────────────────────┐
│  Kubernetes Node 1  │   │  Kubernetes Node 2  │   │  Kubernetes Node 3  │
│  ┌───────────────┐  │   │  ┌───────────────┐  │   │  ┌───────────────┐  │
│  │  Nginx        │  │   │  │  Nginx        │  │   │  │  Nginx        │  │
│  │  Ingress      │  │   │  │  Ingress      │  │   │  │  Ingress      │  │
│  └───────┬───────┘  │   │  └───────┬───────┘  │   │  └───────┬───────┘  │
│          │          │   │          │          │   │          │          │
│  ┌───────┴───────┐  │   │  ┌───────┴───────┐  │   │  ┌───────┴───────┐  │
│  │  Next.js Pods │  │   │  │  Next.js Pods │  │   │  │  Next.js Pods │  │
│  │  (3 replicas) │  │   │  │  (3 replicas) │  │   │  │  (2 replicas) │  │
│  └───────┬───────┘  │   │  └───────┬───────┘  │   │  └───────┬───────┘  │
│          │          │   │          │          │   │          │          │
│  ┌───────┴───────┐  │   │  ┌───────┴───────┐  │   │  ┌───────┴───────┐  │
│  │  Odoo Pods    │  │   │  │  Odoo Pods    │  │   │  │  Odoo Pods    │  │
│  │  (2 replicas) │  │   │  │  (2 replicas) │  │   │  │  (1 replica)  │  │
│  └───────────────┘  │   │  └───────────────┘  │   │  └───────────────┘  │
└─────────────────────┘   └─────────────────────┘   └─────────────────────┘
           │                         │                         │
           └─────────────────────────┼─────────────────────────┘
                                     │
           ┌─────────────────────────┼─────────────────────────┐
           │                         │                         │
           ▼                         ▼                         ▼
┌─────────────────────┐   ┌─────────────────────┐   ┌─────────────────────┐
│  PostgreSQL Primary │   │  PostgreSQL Replica │   │  Redis Cluster      │
│  ┌───────────────┐  │   │  ┌───────────────┐  │   │  ┌───────────────┐  │
│  │  Master Node  │  │   │  │  Standby Node │  │   │  │  Master       │  │
│  │  (Read/Write) │  │◀─▶│  │  (Read Only)  │  │   │  │  + 2 Slaves   │  │
│  └───────────────┘  │   │  └───────────────┘  │   │  └───────────────┘  │
└─────────────────────┘   └─────────────────────┘   └─────────────────────┘
```

### 2.2 Environment Matrix

| Component | Development | Staging | Production |
|-----------|-------------|---------|------------|
| Next.js Instances | 1 | 2 | 6 |
| Odoo Instances | 1 | 2 | 5 |
| PostgreSQL | 1 (Docker) | Primary + Replica | Primary + Replica + Backup |
| Redis | 1 (Docker) | 1 | 3-node Cluster |
| Nginx | 1 | 1 | 3 |
| Storage | Local | S3 (Staging) | S3 + CDN |

## 3. Kubernetes Configuration

### 3.1 Namespace Structure

```yaml
# namespaces.yaml
apiVersion: v1
kind: Namespace
metadata:
  name: sd-ecommerce-prod
  labels:
    environment: production
    project: smart-distribution
    tier: ecommerce
---
apiVersion: v1
kind: Namespace
metadata:
  name: sd-ecommerce-staging
  labels:
    environment: staging
    project: smart-distribution
    tier: ecommerce
---
apiVersion: v1
kind: Namespace
metadata:
  name: sd-ecommerce-dev
  labels:
    environment: development
    project: smart-distribution
    tier: ecommerce
```

### 3.2 Next.js Deployment

```yaml
# nextjs-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nextjs-frontend
  namespace: sd-ecommerce-prod
  labels:
    app: nextjs-frontend
    version: v1
spec:
  replicas: 6
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 2
      maxUnavailable: 1
  selector:
    matchLabels:
      app: nextjs-frontend
  template:
    metadata:
      labels:
        app: nextjs-frontend
        version: v1
    spec:
      containers:
      - name: nextjs
        image: smartdistribution/nextjs-frontend:v1.0.0
        ports:
        - containerPort: 3000
          name: http
        env:
        - name: NODE_ENV
          value: "production"
        - name: NEXT_PUBLIC_API_URL
          value: "https://api.smartdistributionbd.com"
        - name: REDIS_URL
          valueFrom:
            secretKeyRef:
              name: redis-credentials
              key: url
        resources:
          requests:
            memory: "512Mi"
            cpu: "250m"
          limits:
            memory: "1Gi"
            cpu: "500m"
        livenessProbe:
          httpGet:
            path: /api/health
            port: 3000
          initialDelaySeconds: 30
          periodSeconds: 10
          timeoutSeconds: 5
          failureThreshold: 3
        readinessProbe:
          httpGet:
            path: /api/ready
            port: 3000
          initialDelaySeconds: 5
          periodSeconds: 5
          timeoutSeconds: 3
          failureThreshold: 3
```

### 3.3 Odoo Deployment

```yaml
# odoo-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: odoo-backend
  namespace: sd-ecommerce-prod
  labels:
    app: odoo-backend
    version: v1
spec:
  replicas: 5
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 1
  selector:
    matchLabels:
      app: odoo-backend
  template:
    metadata:
      labels:
        app: odoo-backend
        version: v1
    spec:
      containers:
      - name: odoo
        image: smartdistribution/odoo19-backend:v1.0.0
        ports:
        - containerPort: 8069
          name: http
        - containerPort: 8072
          name: longpolling
        env:
        - name: HOST
          value: "postgres-primary"
        - name: USER
          valueFrom:
            secretKeyRef:
              name: postgres-credentials
              key: username
        - name: PASSWORD
          valueFrom:
            secretKeyRef:
              name: postgres-credentials
              key: password
        - name: REDIS_HOST
          value: "redis-master"
        volumeMounts:
        - name: odoo-data
          mountPath: /var/lib/odoo
        - name: odoo-addons
          mountPath: /mnt/extra-addons
        resources:
          requests:
            memory: "1Gi"
            cpu: "500m"
          limits:
            memory: "2Gi"
            cpu: "1000m"
      volumes:
      - name: odoo-data
        persistentVolumeClaim:
          claimName: odoo-data-pvc
      - name: odoo-addons
        persistentVolumeClaim:
          claimName: odoo-addons-pvc
```

## 4. CI/CD Pipeline

### 4.1 GitHub Actions Workflow

```yaml
# .github/workflows/deploy.yml
name: Build and Deploy

on:
  push:
    branches: [main, staging]
  pull_request:
    branches: [main]

env:
  REGISTRY: ghcr.io
  IMAGE_NAME: ${{ github.repository }}

jobs:
  build:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      packages: write
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v3

      - name: Log in to Container Registry
        uses: docker/login-action@v3
        with:
          registry: ${{ env.REGISTRY }}
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}

      - name: Extract metadata
        id: meta
        uses: docker/metadata-action@v5
        with:
          images: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}

      - name: Build and push Next.js
        uses: docker/build-push-action@v5
        with:
          context: ./frontend
          push: true
          tags: ${{ steps.meta.outputs.tags }}-nextjs
          cache-from: type=gha
          cache-to: type=gha,mode=max

      - name: Build and push Odoo
        uses: docker/build-push-action@v5
        with:
          context: ./backend
          push: true
          tags: ${{ steps.meta.outputs.tags }}-odoo
          cache-from: type=gha
          cache-to: type=gha,mode=max

  deploy-staging:
    needs: build
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/staging'
    environment: staging
    steps:
      - name: Deploy to Staging
        run: |
          kubectl set image deployment/nextjs-frontend nextjs=${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:staging-nextjs -n sd-ecommerce-staging
          kubectl set image deployment/odoo-backend odoo=${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:staging-odoo -n sd-ecommerce-staging
          kubectl rollout status deployment/nextjs-frontend -n sd-ecommerce-staging
          kubectl rollout status deployment/odoo-backend -n sd-ecommerce-staging

  deploy-production:
    needs: build
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    environment: production
    steps:
      - name: Deploy to Production
        run: |
          kubectl set image deployment/nextjs-frontend nextjs=${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:main-nextjs -n sd-ecommerce-prod
          kubectl set image deployment/odoo-backend odoo=${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:main-odoo -n sd-ecommerce-prod
          kubectl rollout status deployment/nextjs-frontend -n sd-ecommerce-prod
          kubectl rollout status deployment/odoo-backend -n sd-ecommerce-prod
```

## 5. Backup and Disaster Recovery

### 5.1 Backup Strategy

| Data Type | Frequency | Retention | Method |
|-----------|-----------|-----------|--------|
| Database | Hourly | 30 days | pg_dump + S3 |
| Database | Daily | 90 days | Full backup |
| Files/Images | Daily | 90 days | S3 versioning |
| Configuration | On change | Forever | Git |

### 5.2 Disaster Recovery Plan

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           DISASTER RECOVERY FLOW                                            │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

┌─────────────────┐
│ DISASTER EVENT  │
│ (Zone Failure)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐     ┌─────────────────┐
│ Health Check    │────▶│ Failover        │
│ Fails           │     │ Triggered       │
└─────────────────┘     └────────┬────────┘
                                 │
         ┌───────────────────────┼───────────────────────┐
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│ DNS Failover    │     │ DB Replica      │     │ Traffic         │
│ (Cloudflare)    │     │ Promotion       │     │ Redirection     │
└─────────────────┘     └─────────────────┘     └─────────────────┘
         │                       │                       │
         └───────────────────────┼───────────────────────┘
                                 │
                                 ▼
                        ┌─────────────────┐
                        │ Service         │
                        │ Restored        │
                        └────────┬────────┘
                                 │
                                 ▼
                        ┌─────────────────┐
                        │ Notification    │
                        │ Sent            │
                        └─────────────────┘
```

## 6. Appendix

### 6.1 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Implementation Team | Initial document |

---
*End of Deployment Architecture Diagram*
