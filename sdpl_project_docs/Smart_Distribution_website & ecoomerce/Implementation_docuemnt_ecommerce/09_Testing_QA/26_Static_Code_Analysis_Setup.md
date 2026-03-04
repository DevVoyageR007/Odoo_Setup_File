# Static Code Analysis Setup
## Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | TST-026-SCAS |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | DevOps Engineer |
| **Status** | Draft |

---

## Table of Contents

1. [Tools Overview](#1-tools-overview)
2. [Backend Analysis](#2-backend-analysis)
3. [Frontend Analysis](#3-frontend-analysis)
4. [CI/CD Integration](#4-cicd-integration)

---

## 1. Tools Overview

| Language | Tool | Purpose |
|----------|------|---------|
| Python | Pylint, Flake8, Black | Linting & Formatting |
| Python | Bandit | Security |
| Python | mypy | Type checking |
| JavaScript | ESLint, Prettier | Linting & Formatting |
| TypeScript | tsc | Type checking |
| All | SonarQube | Comprehensive |

---

## 2. Backend Analysis

### 2.1 Configuration

```ini
# .pylintrc
[MESSAGES CONTROL]
disable=C0103,R0903,R0913

[FORMAT]
max-line-length=88

[BASIC]
good-names=i,j,k,ex,Run,_,id,pk
```

### 2.2 Pre-commit Hook

```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/psf/black
    rev: 24.1.0
    hooks:
      - id: black
        language_version: python3.11
  
  - repo: https://github.com/PyCQA/flake8
    rev: 7.0.0
    hooks:
      - id: flake8
        args: ['--max-line-length=88']
  
  - repo: https://github.com/PyCQA/bandit
    rev: 1.7.7
    hooks:
      - id: bandit
        args: ['-ll']
```

---

## 3. Frontend Analysis

### 3.1 ESLint Configuration

```json
// .eslintrc.json
{
  "extends": [
    "next/core-web-vitals",
    "plugin:@typescript-eslint/recommended",
    "plugin:security/recommended"
  ],
  "rules": {
    "@typescript-eslint/no-explicit-any": "error",
    "no-console": ["warn", { "allow": ["error"] }]
  }
}
```

---

## 4. CI/CD Integration

### 4.1 GitHub Actions Workflow

```yaml
# .github/workflows/code-quality.yml
name: Code Quality

on: [push, pull_request]

jobs:
  backend-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: pip install pylint flake8 black bandit
      - run: pylint custom_addons/
      - run: flake8 custom_addons/
      - run: black --check custom_addons/
      - run: bandit -r custom_addons/

  frontend-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
      - run: npm ci
      - run: npm run lint
      - run: npm run type-check

  sonarqube:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: sonarqube-quality-gate-action@master
```

---

**End of Static Code Analysis Setup Document**
