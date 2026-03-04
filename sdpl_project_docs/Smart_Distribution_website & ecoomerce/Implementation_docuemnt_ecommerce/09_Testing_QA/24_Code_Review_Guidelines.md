# Code Review Guidelines
## Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | TST-024-CRG |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Tech Lead |
| **Status** | Draft |

---

## Table of Contents

1. [Review Process](#1-review-process)
2. [Review Checklist](#2-review-checklist)
3. [Backend Review Criteria](#3-backend-review-criteria)
4. [Frontend Review Criteria](#4-frontend-review-criteria)
5. [Review Etiquette](#5-review-etiquette)

---

## 1. Review Process

### 1.1 Review Flow

```
Developer submits PR
        ↓
Automated checks (CI)
        ↓
Reviewer assigned
        ↓
Code review (24h SLA)
        ↓
Comments addressed
        ↓
Approval / Reject
        ↓
Merge to main
```

### 1.2 Review Requirements

| PR Type | Required Approvals | Reviewers |
|---------|-------------------|-----------|
| Feature | 2 | Tech Lead + Domain Expert |
| Bugfix | 1 | Senior Developer |
| Hotfix | 1 (post-merge review) | Tech Lead |
| Documentation | 1 | Any team member |

---

## 2. Review Checklist

### 2.1 General Checks

- [ ] Code follows style guidelines
- [ ] Tests are included
- [ ] No security vulnerabilities
- [ ] No performance regressions
- [ ] Documentation updated
- [ ] Commit messages are clear

### 2.2 Functional Checks

- [ ] Requirements are met
- [ ] Edge cases handled
- [ ] Error handling implemented
- [ ] Logging added appropriately

---

## 3. Backend Review Criteria

### 3.1 Python/Odoo Code

| Aspect | Criteria |
|--------|----------|
| Style | PEP 8 compliant |
| Type hints | Used where appropriate |
| Docstrings | All public methods |
| Complexity | Cyclomatic < 10 |
| SQL | Use ORM, avoid raw SQL |
| Security | Input validation, no injection |

### 3.2 Security Focus Areas

```python
# BAD: SQL injection risk
cr.execute(f"SELECT * FROM products WHERE id = {product_id}")

# GOOD: Parameterized query
cr.execute("SELECT * FROM products WHERE id = %s", (product_id,))
```

---

## 4. Frontend Review Criteria

### 4.1 TypeScript/React

| Aspect | Criteria |
|--------|----------|
| Types | Strict TypeScript |
| Components | Single responsibility |
| Hooks | Follow rules of hooks |
| Accessibility | ARIA labels, keyboard support |
| Performance | No unnecessary re-renders |

### 4.2 Example Review Comments

```typescript
// ❌ Review Comment: Add type safety
const data = useQuery('products');

// ✅ Improved
const { data: products } = useQuery<Product[]>(['products']);
```

---

## 5. Review Etiquette

### 5.1 As a Reviewer

- Be constructive, not critical
- Explain the "why" behind suggestions
- Distinguish between required changes and suggestions
- Respond within 24 hours

### 5.2 As an Author

- Keep PRs small and focused
- Provide context in PR description
- Respond to comments promptly
- Don't take feedback personally

### 5.3 Comment Prefixes

| Prefix | Meaning | Action Required |
|--------|---------|-----------------|
| [BLOCKER] | Must fix | Yes |
| [SUGGESTION] | Consider | No |
| [QUESTION] | Need clarification | Yes |
| [NIT] | Minor style issue | Optional |

---

**End of Code Review Guidelines Document**
