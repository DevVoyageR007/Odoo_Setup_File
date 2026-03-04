# Frontend Development Setup Guide

## Smart Distribution E-Commerce Platform

**Document ID:** FED-FDS-019  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [Prerequisites](#1-prerequisites)
2. [Environment Setup](#2-environment-setup)
3. [Project Initialization](#3-project-initialization)
4. [Development Workflow](#4-development-workflow)
5. [IDE Configuration](#5-ide-configuration)

---

## 1. Prerequisites

### 1.1 Required Software

| Software | Minimum Version | Recommended |
|----------|-----------------|-------------|
| Node.js | 18.17.0 | 20.x LTS |
| npm | 9.x | 10.x |
| Git | 2.40 | Latest |
| VS Code | 1.80 | Latest |

### 1.2 System Requirements

- **OS**: Windows 10/11, macOS 12+, Ubuntu 20.04+
- **RAM**: 8GB minimum, 16GB recommended
- **Storage**: 10GB free space
- **Network**: Stable internet connection

---

## 2. Environment Setup

### 2.1 Node.js Installation

```bash
# Using nvm (recommended)
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash
nvm install 20
nvm use 20
nvm alias default 20

# Verify installation
node --version  # v20.x.x
npm --version   # 10.x.x
```

### 2.2 Git Configuration

```bash
# Configure Git
git config --global user.name "Your Name"
git config --global user.email "your.email@company.com"
git config --global init.defaultBranch main

# Verify
git --version
git config --list
```

---

## 3. Project Initialization

### 3.1 Create Next.js Project

```bash
# Create project with shadcn/ui
npx shadcn-ui@latest init --yes --template next --base-color slate

# Project configuration options:
# - Style: Default (Tailwind CSS)
# - Base color: Slate
# - CSS variables: Yes
# - TypeScript: Yes
# - ESLint: Yes
# - Tailwind CSS: Yes
# - App Router: Yes
# - Import alias: @/*
```

### 3.2 Install Dependencies

```bash
# Core dependencies
npm install @tanstack/react-query zustand

# Forms and validation
npm install react-hook-form zod @hookform/resolvers

# PWA
npm install next-pwa

# Utilities
npm install clsx tailwind-merge
npm install date-fns
npm install lodash-es

# Icons
npm install lucide-react

# Development
npm install -D @types/lodash-es
npm install -D eslint-config-prettier prettier
```

### 3.3 Project Structure

```
my-app/
├── .next/                    # Build output
├── .vscode/                  # VS Code settings
├── public/                   # Static assets
│   ├── icons/               # PWA icons
│   ├── images/              # Static images
│   └── manifest.json        # PWA manifest
├── src/
│   ├── app/                 # Next.js App Router
│   │   ├── api/            # API routes
│   │   ├── (routes)/       # Route groups
│   │   ├── layout.tsx      # Root layout
│   │   ├── page.tsx        # Homepage
│   │   └── globals.css     # Global styles
│   ├── components/          # React components
│   │   ├── ui/             # shadcn/ui components
│   │   ├── layout/         # Layout components
│   │   └── shared/         # Shared components
│   ├── hooks/               # Custom React hooks
│   ├── lib/                 # Utilities
│   │   ├── api/            # API clients
│   │   ├── utils/          # Helper functions
│   │   └── constants/      # Constants
│   ├── stores/              # Zustand stores
│   ├── styles/              # Additional styles
│   └── types/               # TypeScript types
├── .env.local               # Environment variables
├── .eslintrc.json           # ESLint config
├── .prettierrc              # Prettier config
├── next.config.js           # Next.js config
├── package.json
├── tailwind.config.ts       # Tailwind config
└── tsconfig.json            # TypeScript config
```

---

## 4. Development Workflow

### 4.1 Start Development Server

```bash
# Install dependencies
npm install

# Start development server
npm run dev

# Open http://localhost:3000
```

### 4.2 Available Scripts

```json
{
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "next lint",
    "lint:fix": "next lint --fix",
    "format": "prettier --write .",
    "type-check": "tsc --noEmit",
    "test": "jest",
    "test:watch": "jest --watch"
  }
}
```

### 4.3 Environment Variables

```bash
# .env.local
# Copy from .env.example and fill in values

# API
NEXT_PUBLIC_API_URL=http://localhost:8069
API_SECRET=your-api-secret

# Authentication
NEXTAUTH_URL=http://localhost:3000
NEXTAUTH_SECRET=your-nextauth-secret

# Payment
NEXT_PUBLIC_SSLCOMMERZ_STORE_ID=your-store-id
NEXT_PUBLIC_SSLCOMMERZ_STORE_PASSWORD=your-store-password

# Analytics
NEXT_PUBLIC_GA_ID=your-ga-id
```

---

## 5. IDE Configuration

### 5.1 VS Code Extensions

```json
{
  "recommendations": [
    "bradlc.vscode-tailwindcss",
    "esbenp.prettier-vscode",
    "dbaeumer.vscode-eslint",
    "formulahendry.auto-rename-tag",
    "usernamehw.errorlens",
    "mikestead.dotenv",
    "christian-kohler.path-intellisense",
    "ms-vscode.vscode-typescript-next"
  ]
}
```

### 5.2 VS Code Settings

```json
{
  "editor.formatOnSave": true,
  "editor.defaultFormatter": "esbenp.prettier-vscode",
  "editor.codeActionsOnSave": {
    "source.fixAll.eslint": true
  },
  "tailwindCSS.experimental.classRegex": [
    ["cva\\(([^)]*)\\)", "[\"'`]([^\"'`]*).*?["'`]"],
    ["cx\\(([^)]*)\\)", "(?:'|\"|`)([^']*)(?:'|\"|`)"]
  ],
  "typescript.preferences.importModuleSpecifier": "non-relative",
  "typescript.suggest.autoImports": true
}
```

---

## Quick Start Checklist

```
Setup Checklist
├── Install Node.js 20.x
├── Install Git
├── Clone repository
├── Run npm install
├── Copy .env.example to .env.local
├── Configure environment variables
├── Run npm run dev
└── Open http://localhost:3000
```
