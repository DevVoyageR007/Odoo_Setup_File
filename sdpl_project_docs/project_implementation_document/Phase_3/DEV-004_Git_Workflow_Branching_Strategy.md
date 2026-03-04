# GIT WORKFLOW AND BRANCHING STRATEGY
## Smart Distribution ERP Implementation
### DEV-004 | Phase 3: Development Standards & Database

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | DEV-004 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Enterprise Architect |
| Date | February 03, 2026 |
| Classification | Internal - Technical Standard |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Branching Strategy Overview](#2-branching-strategy-overview)
3. [Branch Types and Naming](#3-branch-types-and-naming)
4. [Commit Message Standards](#4-commit-message-standards)
5. [Pull Request Process](#5-pull-request-process)
6. [Merge Strategy](#6-merge-strategy)
7. [Release Management](#7-release-management)
8. [CI/CD Integration](#8-cicd-integration)
9. [Appendices](#9-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Purpose

This document defines the Git workflow, branching strategy, and version control standards for the Smart Distribution ERP Implementation project. All team members MUST follow these standards to ensure code quality, traceability, and smooth collaboration.

### 1.2 Workflow Overview

**Git Flow** is the adopted workflow with the following branch structure:

```
main (production-ready)
  ↑
develop (integration branch)
  ↑
feature/*  bugfix/*  hotfix/*  release/*
```

### 1.3 Quality Gates

All code MUST pass before merge:
- Code review approval (minimum 1 reviewer)
- CI/CD pipeline success
- No merge conflicts
- Up-to-date with target branch

---

## 2. BRANCHING STRATEGY OVERVIEW

### 2.1 Branch Hierarchy

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           BRANCH HIERARCHY                               │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌─────────────┐                                                         │
│  │    main     │  ← Production branch, always deployable                 │
│  │   (v1.0.0)  │    Protected, requires approval                         │
│  └──────┬──────┘                                                         │
│         │                                                                │
│         │ Merge release branches                                          │
│         │                                                                │
│  ┌──────┴──────┐                                                         │
│  │   develop   │  ← Integration branch for features                      │
│  │   (v1.1.0)  │    Auto-deploy to staging                               │
│  └──────┬──────┘                                                         │
│         │                                                                │
│    ┌────┼────┬────────┬────────┐                                         │
│    │    │    │        │        │                                         │
│    ↓    ↓    ↓        ↓        ↓                                         │
│ ┌────┐┌────┐┌────┐ ┌────┐ ┌────┐                                        │
│ │feat││feat││bug │ │hot │ │rel │                                        │
│ │ure ││ure ││fix │ │fix │ │ease│                                        │
│ │/001││/002││/045│ │/001│ │/1.1│                                        │
│ └────┘└────┘└────┘ └────┘ └────┘                                        │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Branch Protection Rules

| Branch | Protection Level | Requirements |
|--------|-----------------|--------------|
| `main` | Strict | 2 approvals, CI pass, up-to-date |
| `develop` | Moderate | 1 approval, CI pass |
| `release/*` | Moderate | 1 approval, CI pass |
| Other | None | Best effort |

---

## 3. BRANCH TYPES AND NAMING

### 3.1 Main Branches

#### main (Production)

```bash
# Purpose: Production-ready code
# Origin: Initialized at project start
# Merges From: release/*, hotfix/*
# Deploys To: Production environment

# NEVER commit directly to main
# ALWAYS merge via pull request
```

#### develop (Integration)

```bash
# Purpose: Integration branch for features
# Origin: Branched from main at project start
# Merges From: feature/*, bugfix/*
# Deploys To: Staging environment

# Reflects latest development changes
# Auto-deployed to staging on every merge
```

### 3.2 Supporting Branches

#### Feature Branches

**Naming:** `feature/SD-[ticket-id]-[short-description]`

```bash
# Create feature branch
git checkout develop
git pull origin develop
git checkout -b feature/SD-001-lc-management-module

# Work on feature
git add .
git commit -m "feat(LC): Add LC management model and views"

# Push and create PR
git push -u origin feature/SD-001-lc-management-module

# After PR approval, merge to develop via GitHub
```

**Examples:**
```
feature/SD-001-lc-management-module
feature/SD-045-credit-limit-calculation
feature/SD-120-api-documentation-update
```

#### Bugfix Branches

**Naming:** `bugfix/SD-[ticket-id]-[short-description]`

```bash
# Create bugfix branch
git checkout develop
git pull origin develop
git checkout -b bugfix/SD-089-landing-cost-rounding-error

# Fix bug
git add .
git commit -m "fix(Landing): Correct rounding in duty calculation"

# Push and create PR
git push -u origin bugfix/SD-089-landing-cost-rounding-error
```

**Examples:**
```
bugfix/SD-089-landing-cost-rounding-error
bugfix/SD-102-inventory-stock-update-failure
```

#### Hotfix Branches

**Naming:** `hotfix/SD-[ticket-id]-[short-description]`

```bash
# Create hotfix from main
git checkout main
git pull origin main
git checkout -b hotfix/SD-099-production-invoice-error

# Apply fix
git add .
git commit -m "hotfix(Invoice): Fix critical invoice posting error"

# Push and create PR to main AND develop
git push -u origin hotfix/SD-099-production-invoice-error

# After merge to main, tag release
git tag -a v1.0.1 -m "Hotfix release v1.0.1"
git push origin v1.0.1
```

**Examples:**
```
hotfix/SD-099-production-invoice-error
hotfix/SD-105-security-vulnerability-patch
```

#### Release Branches

**Naming:** `release/v[major].[minor].[patch]`

```bash
# Create release branch
git checkout develop
git pull origin develop
git checkout -b release/v1.1.0

# Version bump, final testing
git add .
git commit -m "chore(release): Bump version to 1.1.0"

# Push and create PR to main
git push -u origin release/v1.1.0

# After merge to main, tag and merge back to develop
git checkout main
git pull origin main
git tag -a v1.1.0 -m "Release version 1.1.0"
git push origin v1.1.0

git checkout develop
git merge main  # Merge release changes back to develop
```

**Examples:**
```
release/v1.0.0
release/v1.1.0
release/v2.0.0
```

#### Documentation Branches

**Naming:** `docs/SD-[ticket-id]-[short-description]`

```bash
git checkout develop
git checkout -b docs/SD-150-api-documentation-update

# Update documentation
git add .
git commit -m "docs(API): Update REST API documentation"

git push -u origin docs/SD-150-api-documentation-update
```

### 3.3 Branch Naming Rules

**MANDATORY RULES:**

1. **Lowercase only**: `feature/SD-001` not `Feature/SD-001`
2. **Hyphens for separators**: `lc-management` not `lc_management`
3. **Include ticket ID**: Always reference SD ticket number
4. **Descriptive**: Maximum 50 characters for description
5. **No special characters**: Only alphanumeric and hyphens

**VALID Examples:**
```
feature/SD-001-lc-management-module
feature/SD-045-credit-limit-calc
bugfix/SD-089-landing-cost-rounding
hotfix/SD-099-invoice-posting-error
docs/SD-150-api-doc-update
refactor/SD-200-optimize-queries
```

**INVALID Examples:**
```
feature_LC_management       # Wrong separator
Feature/SD-001              # Uppercase
feature/001                 # Missing SD prefix
feature/sd-001              # Wrong case
feature/SD001               # Missing hyphen
feature/SD-001_             # Trailing underscore
feature/SD-001-long-description-that-exceeds-fifty-characters-limit
```

---

## 4. COMMIT MESSAGE STANDARDS

### 4.1 Conventional Commits Format

**FORMAT:**
```
<type>(<scope>): <subject>

<body>

<footer>
```

### 4.2 Commit Types

| Type | Use For | Example |
|------|---------|---------|
| `feat` | New features | `feat(LC): Add LC amendment tracking` |
| `fix` | Bug fixes | `fix(Landing): Correct VAT calculation` |
| `docs` | Documentation | `docs(README): Update setup instructions` |
| `style` | Code style changes | `style(PEP8): Fix indentation` |
| `refactor` | Code refactoring | `refactor(Models): Extract common logic` |
| `perf` | Performance improvements | `perf(Queries): Add database indexes` |
| `test` | Test additions/changes | `test(LC): Add unit tests for amendment` |
| `chore` | Maintenance tasks | `chore(deps): Update requirements.txt` |
| `ci` | CI/CD changes | `ci(GitHub): Add deployment workflow` |

### 4.3 Scopes

| Scope | Description |
|-------|-------------|
| `LC` | LC Management module |
| `Landing` | Landing Cost module |
| `Credit` | Credit Control module |
| `VAT` | Bangladesh VAT module |
| `Sales` | Sales module customizations |
| `Purchase` | Purchase module customizations |
| `Inventory` | Inventory module customizations |
| `MRP` | Manufacturing module customizations |
| `Account` | Accounting module customizations |
| `API` | API/Integration layer |
| `UI` | User interface components |
| `DB` | Database changes |
| `Config` | Configuration changes |
| `Security` | Security-related changes |
| `Docs` | Documentation |
| `Tests` | Test infrastructure |
| `CI` | CI/CD pipeline |

### 4.4 Subject Line Rules

1. **Maximum 50 characters**
2. **No period at end**
3. **Use imperative mood**: "Add" not "Added" or "Adds"
4. **Capitalize first letter**

```
# CORRECT
feat(LC): Add LC amendment tracking
fix(Landing): Correct VAT calculation for CIF value
docs(API): Update authentication examples

# INCORRECT
feat(LC): added lc amendment tracking.     # Past tense + period
feat(LC): Adding LC amendment tracking      # Gerund
feat(LC): add lc amendment tracking         # Lowercase start
```

### 4.5 Body (Optional but Recommended)

```
feat(LC): Add LC amendment tracking

Implement comprehensive amendment tracking for Letters of Credit:
- Track amendment history with before/after values
- Calculate amendment fees
- Generate amendment documents
- Email notifications to stakeholders

Amendments can be created from the LC form by users with
LC Manager role. All amendments require approval before
being applied to the LC.

Refs: SD-001, SD-045
```

### 4.6 Footer (Optional)

```
# Breaking change indicator
BREAKING CHANGE: LC amendment API response format changed

# Issue references
Closes: SD-001
Refs: SD-045, SD-089

# Co-authors
Co-authored-by: Developer Name <developer@example.com>
```

### 4.7 Complete Commit Message Examples

```
feat(LC): Add multi-currency support for LC values

Implement multi-currency handling for Letter of Credit operations:
- Store LC value in original currency
- Maintain exchange rate history
- Calculate BDT equivalent on demand
- Handle exchange rate changes

The LC model now tracks both the original currency value
and the BDT equivalent at opening time. Subsequent exchange
rate changes are tracked separately for forex gain/loss
calculations.

Technical changes:
- Added currency_id field to lc.management
- Added exchange_rate_opening and exchange_rate_settlement
- Computed field lc_value_bdt for quick access
- Updated landing cost calculation to use appropriate rates

Closes: SD-023
Refs: SD-001
```

```
fix(Landing): Correct sequential duty calculation order

The duty calculation was applying VAT before Supplementary
Duty, which is incorrect per Bangladesh Customs regulations.

Correct order:
1. Customs Duty (CD) on CIF
2. Regulatory Duty (RD) on (CIF + CD)
3. Supplementary Duty (SD) on (CIF + CD + RD)
4. VAT on (CIF + CD + RD + SD)
5. AIT on (CIF + CD + RD + SD)
6. ATV on total

This fix ensures compliance with NBR regulations and
produces accurate landed cost calculations.

Fixes: SD-089
```

---

## 5. PULL REQUEST PROCESS

### 5.1 Pull Request Template

```markdown
## Description
<!-- Brief description of changes -->
Implements LC amendment tracking with full history, approval workflow,
and automated email notifications.

## Related Issues
<!-- Link to related tickets -->
Closes: SD-001
Refs: SD-045, SD-089

## Type of Change
<!-- Mark relevant options -->
- [ ] Bug fix (non-breaking change which fixes an issue)
- [x] New feature (non-breaking change which adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update
- [ ] Code refactoring
- [ ] Performance improvement

## Testing
<!-- Describe testing performed -->
- [x] Unit tests added/updated
- [x] Integration tests added/updated
- [x] Manual testing performed
- [x] All tests pass locally

Test coverage: 94% of new code

## Checklist
<!-- Verify all items -->
- [x] Code follows project style guidelines (PEP 8, ESLint)
- [x] Self-review completed
- [x] Code is commented appropriately
- [x] Documentation updated (docstrings, README)
- [x] No new warnings generated
- [x] Database migrations included if needed
- [x] Security considerations addressed

## Screenshots (if applicable)
<!-- Include UI screenshots for frontend changes -->
![LC Amendment Form](screenshots/lc-amendment-form.png)

## Database Changes
<!-- Describe any database schema changes -->
- Added `lc_amendment` table
- Added `amendment_ids` One2many to `lc_management`
- Created indexes on `lc_amendment(lc_id, state)`

## Deployment Notes
<!-- Any special deployment considerations -->
- Run `python manage.py migrate` to apply database changes
- Restart Celery workers for email notifications

## Additional Notes
<!-- Any other information for reviewers -->
The amendment approval workflow requires users to have the
`group_lc_manager` role. Regular LC users can create amendments
but cannot approve them.
```

### 5.2 PR Review Process

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         PR REVIEW WORKFLOW                               │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  1. AUTHOR SUBMITS PR                                                   │
│     └── Complete PR template                                             │
│     └── Link related tickets                                             │
│     └── Request specific reviewers if needed                             │
│                                                                          │
│  2. AUTOMATED CHECKS                                                    │
│     └── CI pipeline runs (tests, linting)                               │
│     └── Code coverage check                                              │
│     └── Security scan                                                    │
│                                                                          │
│  3. CODE REVIEW                                                         │
│     └── Reviewers examine code                                           │
│     └── Comments posted with suggestions                                 │
│     └── Author addresses feedback                                        │
│                                                                          │
│  4. APPROVAL                                                            │
│     └── Required approvals obtained                                      │
│     └── CI checks passing                                                │
│     └── No unresolved conversations                                      │
│                                                                          │
│  5. MERGE                                                               │
│     └── Squash and merge (default)                                       │
│     └── Delete feature branch                                            │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 5.3 Review Checklist for Reviewers

```markdown
## Code Review Checklist

### Functionality
- [ ] Code implements requirements correctly
- [ ] Edge cases are handled appropriately
- [ ] Error handling is comprehensive
- [ ] No obvious bugs or logic errors

### Code Quality
- [ ] Follows project coding standards
- [ ] Functions are appropriately sized
- [ ] No code duplication (DRY principle)
- [ ] Clean, readable, maintainable code

### Testing
- [ ] Unit tests provided for new functionality
- [ ] Tests cover edge cases
- [ ] Code coverage meets targets (90% backend, 80% frontend)

### Security
- [ ] No SQL injection vulnerabilities
- [ ] Input validation present
- [ ] No hardcoded credentials

### Performance
- [ ] No obvious performance issues
- [ ] Database queries are optimized
- [ ] No N+1 query problems

### Documentation
- [ ] Code is appropriately commented
- [ ] Complex logic is explained
- [ ] Public APIs are documented
```

### 5.4 Review Comment Guidelines

| Type | Prefix | Example | Required Action |
|------|--------|---------|-----------------|
| Blocking | `[BLOCKING]` | `[BLOCKING] This introduces SQL injection` | Must fix |
| Suggestion | `[SUGGESTION]` | `[SUGGESTION] Consider using a constant here` | Optional |
| Question | `[QUESTION]` | `[QUESTION] Why is this limit 100?` | Clarify |
| Praise | `[PRAISE]` | `[PRAISE] Nice use of list comprehension` | None |
| Nitpick | `[NIT]` | `[NIT] Extra blank line here` | Optional |

---

## 6. MERGE STRATEGY

### 6.1 Squash and Merge (Default)

**USE** for feature branches with multiple commits.

```
Before:
  main: A---B---C
                    \
  feature:          D---E---F---G (multiple WIP commits)

After Squash and Merge:
  main: A---B---C---H
                    
Where H = "feat(LC): Add amendment tracking"
  - Squashed D, E, F, G into single commit
  - Clean history on main
```

**Result Commit Message:**
```
feat(LC): Add LC amendment tracking (#123)

* Add amendment model and views

* Implement approval workflow

* Add email notifications

* Add unit tests

Closes: SD-001
```

### 6.2 Merge Commit (Exceptional)

**USE** only when preserving commit history is important.

**Requires:** Technical Lead approval

```
Before:
  main: A---B---C
                    \
  feature:          D---E---F

After Merge Commit:
  main: A---B---C---M
                 /   /
                D---E---F

Where M is the merge commit
```

### 6.3 Rebase (Alternative)

**USE** to keep linear history without merge commits.

```bash
# On feature branch
git fetch origin
git rebase origin/develop

# If conflicts
git rebase --continue

# Force push after rebase
git push --force-with-lease origin feature/SD-001
```

---

## 7. RELEASE MANAGEMENT

### 7.1 Semantic Versioning

**FORMAT:** `v[MAJOR].[MINOR].[PATCH]`

| Version Component | Increment When | Example |
|-------------------|----------------|---------|
| MAJOR | Breaking changes | `v1.0.0` → `v2.0.0` |
| MINOR | New features (backward compatible) | `v1.0.0` → `v1.1.0` |
| PATCH | Bug fixes | `v1.0.0` → `v1.0.1` |

### 7.2 Release Process

```bash
# 1. Create release branch from develop
git checkout develop
git pull origin develop
git checkout -b release/v1.1.0

# 2. Version bump
# Update __manifest__.py version
# Update version constants
# Update CHANGELOG.md

git add .
git commit -m "chore(release): Prepare v1.1.0 release"

# 3. Push release branch
git push -u origin release/v1.1.0

# 4. Create PR to main
# - Full regression testing
# - UAT sign-off
# - Security scan

# 5. After merge to main
git checkout main
git pull origin main
git tag -a v1.1.0 -m "Release v1.1.0

Features:
- LC amendment tracking
- Credit control workflow
- Bangladesh VAT compliance

Bug Fixes:
- Landing cost calculation accuracy
- Inventory stock update timing
"
git push origin v1.1.0

# 6. Merge back to develop
git checkout develop
git merge main
git push origin develop

# 7. Create GitHub Release with notes
```

### 7.3 Hotfix Process

```bash
# 1. Create hotfix branch from main
git checkout main
git pull origin main
git checkout -b hotfix/SD-099-critical-fix

# 2. Apply fix and commit
git add .
git commit -m "hotfix(Security): Fix authentication bypass vulnerability

Fixes critical vulnerability where unauthenticated users
could access LC records via direct URL.

Fixes: SD-099"

# 3. Push and create PR to main
git push -u origin hotfix/SD-099-critical-fix

# 4. After merge to main
git checkout main
git pull origin main
git tag -a v1.0.1 -m "Hotfix v1.0.1 - Security fix"
git push origin v1.0.1

# 5. Cherry-pick or merge to develop
git checkout develop
git cherry-pick <hotfix-commit-hash>
# OR
git merge main
git push origin develop
```

### 7.4 Version Tags

**ALWAYS** tag releases:

```bash
# Annotated tag (preferred)
git tag -a v1.0.0 -m "Initial production release"

# Lightweight tag (not recommended for releases)
git tag v1.0.0

# Push tags
git push origin v1.0.0

# Push all tags
git push origin --tags

# List tags
git tag -l "v1.*"

# Delete tag (if needed)
git tag -d v1.0.0
git push origin --delete v1.0.0
```

---

## 8. CI/CD INTEGRATION

### 8.1 GitHub Actions Workflow

```yaml
# .github/workflows/ci.yml
name: CI

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main, develop]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pylint pytest coverage
      
      - name: Lint with Pylint
        run: pylint --rcfile=.pylintrc addons/
      
      - name: Run tests
        run: pytest --cov=addons --cov-report=xml
      
      - name: Check coverage
        run: |
          coverage report --fail-under=90
      
      - name: Security scan
        run: bandit -r addons/
```

### 8.2 Branch Protection Rules

```yaml
# Main branch protection
main:
  protection:
    required_pull_request_reviews:
      required_approving_review_count: 2
      require_code_owner_reviews: true
    required_status_checks:
      strict: true
      contexts:
        - CI
        - Code Coverage
    enforce_admins: true
    restrictions:
      users: []
      teams: ['senior-developers']

# Develop branch protection
develop:
  protection:
    required_pull_request_reviews:
      required_approving_review_count: 1
    required_status_checks:
      strict: true
      contexts:
        - CI
```

---

## 9. APPENDICES

### Appendix A: Git Configuration

```bash
# Configure git user
git config user.name "Your Name"
git config user.email "your.email@unisoftbd.com"

# Configure default editor
git config core.editor "code --wait"

# Configure pull behavior
git config pull.rebase false  # Merge on pull

# Configure push behavior
git config push.default simple

# Aliases for common commands
git config alias.co checkout
git config alias.br branch
git config alias.ci commit
git config alias.st status
git config alias.lg "log --oneline --graph --decorate"
git config alias.last "log -1 HEAD"
```

### Appendix B: Common Git Commands

```bash
# Daily workflow
git checkout develop
git pull origin develop
git checkout -b feature/SD-XXX-description

# Make changes
git add .
git commit -m "feat(Scope): Description"
git push -u origin feature/SD-XXX-description

# Update feature branch
git checkout develop
git pull origin develop
git checkout feature/SD-XXX-description
git rebase develop
# OR
git merge develop

# Undo changes
git checkout -- filename          # Discard file changes
git reset HEAD filename           # Unstage file
git reset --soft HEAD~1           # Undo last commit (keep changes)
git reset --hard HEAD~1           # Undo last commit (discard changes)

# Stash changes
git stash                         # Stash current changes
git stash list                    # List stashes
git stash pop                     # Apply and remove stash
git stash apply                   # Apply but keep stash

# View history
git log --oneline --graph -20     # Compact history with graph
git log --author="Name"           # Filter by author
git log --grep="keyword"          # Filter by commit message
git blame filename                # Line-by-line author info

# Compare changes
git diff                          # Unstaged changes
git diff --staged                 # Staged changes
git diff branch1 branch2          # Compare branches
```

### Appendix C: Emergency Procedures

```bash
# Recover deleted branch
git reflog
# Find the commit hash before deletion
git checkout -b branch-name commit-hash

# Force push after rebase (careful!)
git push --force-with-lease origin branch-name

# Revert a pushed commit
git revert commit-hash
git push origin branch-name

# Cherry-pick a commit from another branch
git checkout target-branch
git cherry-pick commit-hash
```

---

**End of Document - DEV-004 Git Workflow and Branching Strategy**
