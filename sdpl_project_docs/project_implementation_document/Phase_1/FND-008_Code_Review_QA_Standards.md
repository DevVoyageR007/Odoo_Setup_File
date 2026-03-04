# CODE REVIEW AND QUALITY ASSURANCE STANDARDS
## Smart Distribution ERP Implementation
### FND-008 | Phase 1: Foundation Documents

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | FND-008 |
| Version | 1.0 |
| Status | Final |
| Author | Senior QA Engineer |
| Date | February 03, 2026 |

---

**Document Approval**
| Role | Name | Signature | Date |
|------|------|-----------|------|
| Project Manager | [To be filled] | _____________ | _______ |
| Technical Lead | [To be filled] | _____________ | _______ |
| QA Lead | [To be filled] | _____________ | _______ |

---

**Revision History**
| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-03 | Senior QA Engineer | Initial release |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Code Review Philosophy](#2-code-review-philosophy)
3. [Code Review Process](#3-code-review-process)
4. [Quality Assurance Standards](#4-quality-assurance-standards)
5. [Static Code Analysis Tools](#5-static-code-analysis-tools)
6. [Code Coverage Requirements](#6-code-coverage-requirements)
7. [Continuous Integration Quality Gates](#7-continuous-integration-quality-gates)
8. [Testing Standards](#8-testing-standards)
9. [Documentation Requirements](#9-documentation-requirements)
10. [Quality Metrics and Reporting](#10-quality-metrics-and-reporting)
11. [Appendices](#11-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Quality Vision

The Smart Distribution ERP Implementation project is committed to delivering **zero-defect code** through rigorous, systematic quality assurance practices. Every line of code committed to the repository must meet the highest standards of quality, security, performance, and maintainability.

**Quality Vision Statement:**
> "Quality is not an act, it is a habit. Every developer is responsible for the quality of the code they produce, and every reviewer is accountable for the quality of the code they approve."

### 1.2 Quality Objectives

The following quality objectives have been established for the Smart Distribution ERP project:

| Objective | Target | Measurement |
|-----------|--------|-------------|
| Backend Code Coverage | ≥ 90% | coverage.py reports |
| Frontend Code Coverage | ≥ 80% | Jest/Istanbul reports |
| Code Review Turnaround | ≤ 24 hours | GitHub PR metrics |
| Critical Defect Density | 0 per release | Production defect tracking |
| Major Defect Density | ≤ 2 per 1000 LOC | QA defect reports |
| Minor Defect Density | ≤ 5 per 1000 LOC | QA defect reports |
| Cyclomatic Complexity | ≤ 10 per function | Pylint/ESLint analysis |
| Security Vulnerabilities | 0 critical/high | Snyk/Bandit scans |

### 1.3 Quality Principles

**1. Prevention Over Detection**
- Invest in quality at the source through rigorous code review
- Catch defects before they reach testing or production
- Build quality into the development process, not inspect it in afterward

**2. Shared Responsibility**
- Every team member is responsible for code quality
- Reviewers are accountable for defects they approve
- Authors must actively seek and address feedback

**3. Continuous Improvement**
- Learn from every defect and review comment
- Update standards based on project learnings
- Measure and improve quality metrics continuously

**4. Constructive Collaboration**
- Code review is a learning opportunity, not criticism
- Focus on the code, not the author
- Provide actionable, specific feedback

### 1.4 Scope

This document applies to all code developed for the Smart Distribution ERP Implementation, including:

- Python 3.11 backend code (Odoo modules, models, controllers)
- JavaScript frontend code (OWL framework components)
- XML view definitions and QWeb templates
- PostgreSQL database migrations and scripts
- Configuration files and deployment scripts
- Test code (unit, integration, end-to-end)

---

## 2. CODE REVIEW PHILOSOPHY

### 2.1 Purpose of Code Review

Code review serves multiple critical purposes in the development lifecycle:

**Defect Prevention**
- Identify bugs, logic errors, and edge cases before testing
- Catch security vulnerabilities and performance issues early
- Ensure error handling and validation are comprehensive

**Knowledge Sharing**
- Distribute knowledge across the team
- Onboard new developers through collaborative review
- Maintain consistent coding practices

**Quality Assurance**
- Enforce coding standards and best practices
- Ensure test coverage requirements are met
- Verify documentation completeness

**Design Validation**
- Validate architectural decisions
- Ensure consistency with existing patterns
- Identify potential maintainability issues

### 2.2 Review Culture

**Constructive Feedback Principles**

1. **Be Specific**: "This variable name is unclear" instead of "This is bad code"
2. **Explain Why**: Provide rationale for suggestions
3. **Offer Alternatives**: Suggest specific improvements
4. **Acknowledge Good Work**: Highlight what is done well
5. **Assume Positive Intent**: Trust the author did their best work

**Tone Guidelines**

| ❌ Avoid | ✅ Use Instead |
|----------|----------------|
| "You should..." | "Consider..." |
| "This is wrong" | "This might cause issues because..." |
| "Why did you..." | "What was the reasoning behind..." |
| "Fix this" | "Please address: [specific issue]" |

### 2.3 Reviewer Responsibilities

Every code reviewer MUST verify the following before approval:

**Functionality**
- [ ] Code implements the requirements correctly
- [ ] Edge cases are handled appropriately
- [ ] Error handling is comprehensive
- [ ] No obvious bugs or logic errors

**Code Quality**
- [ ] Follows project coding standards
- [ ] No code smells or anti-patterns
- [ ] Appropriate level of abstraction
- [ ] Clean, readable, maintainable code

**Testing**
- [ ] Unit tests are provided for new functionality
- [ ] Tests cover edge cases and error conditions
- [ ] Existing tests are not broken
- [ ] Coverage targets are met

**Security**
- [ ] No SQL injection vulnerabilities
- [ ] No XSS vulnerabilities
- [ ] Proper input validation
- [ ] Sensitive data is protected

**Performance**
- [ ] No obvious performance issues
- [ ] Database queries are optimized
- [ ] No N+1 query problems
- [ ] Memory usage is appropriate

**Documentation**
- [ ] Code is appropriately commented
- [ ] Complex logic is explained
- [ ] Public APIs are documented
- [ ] README files are updated if needed

### 2.4 Author Responsibilities

The code author MUST ensure the following before submitting for review:

**Pre-Submission Checklist**
- [ ] All requirements are implemented
- [ ] Self-review completed
- [ ] All tests pass locally
- [ ] Code coverage meets targets
- [ ] Linting passes with no errors
- [ ] Documentation is complete
- [ ] Commit messages are clear and descriptive

**During Review**
- [ ] Respond to all comments within 24 hours
- [ ] Make requested changes promptly
- [ ] Request clarification on unclear feedback
- [ ] Push updates as separate commits for tracking

**After Approval**
- [ ] Squash commits if required
- [ ] Ensure CI passes before merge
- [ ] Monitor for post-merge issues

---

## 3. CODE REVIEW PROCESS

### 3.1 Pull Request Workflow

**Branch Naming Convention**

```
feature/ERP-[ticket-number]-short-description
bugfix/ERP-[ticket-number]-short-description
hotfix/ERP-[ticket-number]-short-description
refactor/ERP-[ticket-number]-short-description
docs/ERP-[ticket-number]-short-description
```

**Workflow Steps**

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    CODE REVIEW WORKFLOW                                  │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  1. CREATE BRANCH                                                        │
│     └── git checkout -b feature/ERP-001-inventory-tracking              │
│                                                                          │
│  2. DEVELOP & COMMIT                                                     │
│     ├── Write code following standards                                   │
│     ├── Write comprehensive tests                                        │
│     ├── Run local tests and linting                                      │
│     └── Commit with descriptive messages                                 │
│                                                                          │
│  3. PUSH & CREATE PR                                                     │
│     ├── git push origin feature/ERP-001-inventory-tracking              │
│     ├── Create PR using template                                         │
│     ├── Link to related tickets                                          │
│     └── Assign reviewers                                                 │
│                                                                          │
│  4. CODE REVIEW                                                          │
│     ├── Automated checks run (CI)                                        │
│     ├── Reviewers examine code                                           │
│     ├── Author addresses feedback                                        │
│     └── Re-review if needed                                              │
│                                                                          │
│  5. APPROVAL & MERGE                                                     │
│     ├── Obtain required approvals                                        │
│     ├── Resolve any conflicts                                            │
│     ├── Merge to main branch                                             │
│     └── Delete feature branch                                            │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

**Pull Request Template**

```markdown
## Description
Brief description of the changes

## Related Ticket(s)
- ERP-XXX

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update
- [ ] Refactoring

## Testing
- [ ] Unit tests added/updated
- [ ] Integration tests added/updated
- [ ] Manual testing performed
- [ ] All tests pass locally

## Checklist
- [ ] Code follows project style guidelines
- [ ] Self-review completed
- [ ] Code is commented appropriately
- [ ] Documentation updated
- [ ] No new warnings generated

## Screenshots (if applicable)
[Include UI screenshots for frontend changes]

## Additional Notes
[Any additional information for reviewers]
```

### 3.2 Review Checklist by Language

**Python/Odoo Code Review Checklist**

```markdown
□ FUNCTIONALITY
  □ Implements requirements correctly
  □ Handles edge cases appropriately
  □ Error handling is comprehensive
  □ Input validation is present
  □ No obvious security vulnerabilities

□ CODE STRUCTURE
  □ Single Responsibility Principle followed
  □ Functions are appropriately sized (< 50 lines)
  □ Cyclomatic complexity ≤ 10
  □ No code duplication (DRY principle)
  □ Proper use of Odoo ORM

□ ODOO BEST PRACTICES
  □ Models extend correct base classes
  □ Field definitions use appropriate types
  □ Constraints use proper decorators
  □ Compute methods have @api.depends
  □ Access rights are defined
  □ Record rules are implemented

□ DATABASE
  □ Migrations are provided if schema changes
  □ Indexes defined for frequently queried fields
  □ No N+1 query issues
  □ Transactions used appropriately

□ TESTING
  □ Unit tests cover new functionality
  □ Tests cover success and failure cases
  □ Mocking used appropriately
  □ Test data properly isolated
  □ Coverage ≥ 90%

□ DOCUMENTATION
  □ Docstrings present for public methods
  □ Complex logic is commented
  □ README updated if needed
  □ Changelog updated

□ PERFORMANCE
  □ No obvious performance issues
  □ Queries are optimized
  □ Caching considered where appropriate
```

**JavaScript/OWL Code Review Checklist**

```markdown
□ FUNCTIONALITY
  □ Component renders correctly
  □ State management is correct
  □ Event handlers work as expected
  □ Props are validated
  □ Lifecycle methods used correctly

□ CODE STRUCTURE
  □ Components are appropriately sized
  □ Logic is separated from presentation
  □ Reusable code is extracted
  □ No memory leaks

□ OWL BEST PRACTICES
  □ Correct use of reactive state
  □ Proper use of useState, useRef, useEnv
  □ Templates use proper QWeb syntax
  □ Component hierarchy is logical
  □ Event naming follows conventions

□ TESTING
  □ Component tests are provided
  □ User interactions are tested
  □ Async operations are mocked
  □ Coverage ≥ 80%

□ UI/UX
  □ Responsive design considered
  □ Accessibility requirements met
  □ Loading states handled
  □ Error states handled
```

**XML/QWeb Code Review Checklist**

```markdown
□ STRUCTURE
  □ Proper XML syntax
  □ Valid Odoo view types
  □ Inheritance is correct
  □ Groups and permissions applied

□ BEST PRACTICES
  □ Fields have appropriate widgets
  □ Domains are optimized
  □ Context is properly set
  □ Actions have proper security
```

### 3.3 Review Timelines

**Standard Review Timeline: 24 Hours**

| Complexity | Lines of Code | Review Time |
|------------|---------------|-------------|
| Simple | < 100 lines | 4-8 hours |
| Standard | 100-500 lines | 24 hours |
| Complex | 500-1000 lines | 48 hours |
| Critical | > 1000 lines | Scheduled review meeting |

**Timeline Requirements**

- **Initial Review**: Reviewers must provide initial feedback within 24 hours of PR creation
- **Response Time**: Authors must respond to comments within 24 hours
- **Re-review**: Changes must be re-reviewed within 12 hours of update
- **Escalation**: If review is pending beyond 48 hours, escalate to Tech Lead

### 3.4 Approval Requirements

**Standard Changes**
- 1 approval required from any senior developer

**Critical Changes** (Require 2 Approvals)
- Changes to core business logic
- Database schema modifications
- Security-related changes
- Changes to critical paths (order processing, inventory, financial)
- Changes affecting multiple modules
- Third-party library additions
- Configuration changes affecting production

**Emergency/Hotfix Changes**
- 1 approval required
- Post-merge review required within 24 hours
- Full review process applies retroactively

### 3.5 Handling Review Comments

**Comment Classification**

| Type | Description | Required Action |
|------|-------------|-----------------|
| **Blocking** | Must be addressed before merge | Mandatory fix |
| **Suggestion** | Recommended improvement | Discuss with reviewer |
| **Question** | Seeking clarification | Response required |
| **Nitpick** | Minor style preference | Optional |
| **Praise** | Acknowledging good work | None needed |

**Resolution Process**

1. **Author Actions**
   - Acknowledge each comment
   - Make required changes
   - Respond to questions
   - Resolve comments when addressed
   - Request re-review

2. **Dispute Resolution**
   - Discuss directly with reviewer
   - If unresolved, involve Tech Lead
   - Document final decision
   - Update standards if pattern emerges

3. **Change Tracking**
   - Push changes as separate commits
   - Reference PR comments in commit messages
   - Do not force-push during active review

### 3.6 Merge Strategy

**Squash and Merge** (Default)

```
Feature Branch Commits:
  commit 1: Initial implementation
  commit 2: Add tests
  commit 3: Fix review comments
  commit 4: Fix typo

After Squash:
  main: ERP-001: Implement inventory tracking feature
  - Add inventory tracking models
  - Implement tracking logic
  - Add comprehensive tests
```

**When to Use Squash and Merge**
- Feature branches with multiple small commits
- Work-in-progress commits
- Commits with messages like "fix", "wip", "address feedback"

**Merge Commit** (Exceptional)
- Large feature branches with logical commit groups
- Branches where commit history has value
- Requires Tech Lead approval

**Pre-Merge Checklist**

- [ ] All required approvals obtained
- [ ] All CI checks passing
- [ ] No merge conflicts
- [ ] Branch is up to date with main
- [ ] Code coverage meets targets
- [ ] Security scans clear
- [ ] Documentation updated

---

## 4. QUALITY ASSURANCE STANDARDS

### 4.1 Code Quality Metrics

**Complexity Metrics**

| Metric | Target | Maximum | Tool |
|--------|--------|---------|------|
| Cyclomatic Complexity | ≤ 5 | 10 | Pylint, radon |
| Cognitive Complexity | ≤ 10 | 15 | SonarQube |
| Maintainability Index | ≥ 80 | 60 | radon |
| Lines per Function | ≤ 30 | 50 | Pylint |
| Parameters per Function | ≤ 4 | 7 | Pylint |
| Nesting Depth | ≤ 3 | 5 | Pylint |

**Example: Cyclomatic Complexity Calculation**

```python
# BAD: Cyclomatic complexity = 8 (too high)
def process_order_bad(order):
    if order.state == 'draft':
        if order.customer_id:
            if order.total > 0:
                if order.payment_method:
                    if order.items:
                        for item in order.items:
                            if item.quantity > 0:
                                if item.price > 0:
                                    process_item(item)
                                else:
                                    raise ValueError("Invalid price")
                            else:
                                raise ValueError("Invalid quantity")
                    else:
                        raise ValueError("No items")
                else:
                    raise ValueError("No payment method")
            else:
                raise ValueError("Total must be positive")
        else:
            raise ValueError("Customer required")
    else:
        raise ValueError("Order must be in draft state")

# GOOD: Cyclomatic complexity = 2 (refactored)
def process_order_good(order):
    _validate_order_state(order)
    _validate_customer(order)
    _validate_total(order)
    _validate_payment(order)
    _validate_items(order)
    _process_items(order.items)

def _validate_order_state(order):
    if order.state != 'draft':
        raise ValueError("Order must be in draft state")

def _validate_customer(order):
    if not order.customer_id:
        raise ValueError("Customer required")
    
def _validate_total(order):
    if order.total <= 0:
        raise ValueError("Total must be positive")

def _validate_payment(order):
    if not order.payment_method:
        raise ValueError("No payment method")

def _validate_items(order):
    if not order.items:
        raise ValueError("No items")
    for item in order.items:
        _validate_item(item)

def _validate_item(item):
    if item.quantity <= 0:
        raise ValueError("Invalid quantity")
    if item.price <= 0:
        raise ValueError("Invalid price")

def _process_items(items):
    for item in items:
        process_item(item)
```

**Code Smell Thresholds**

| Smell Type | Threshold | Action |
|------------|-----------|--------|
| Duplicate Code | 0 blocks | Must eliminate |
| Long Methods | 0 methods > 50 lines | Refactor |
| Large Classes | 0 classes > 500 lines | Split |
| Deep Nesting | 0 functions > 3 levels | Refactor |
| Commented Code | 0 lines | Remove |
| TODO Comments | Track in tickets | Convert to tickets |
| Magic Numbers | 0 | Use constants |

### 4.2 Testing Requirements

**Test Pyramid for Smart Distribution ERP**

```
                    /\
                   /  \
                  / E2E \          10%  (Critical paths only)
                 /________\
                /          \
               / Integration \   30%  (Module interactions)
              /______________\
             /                \
            /      Unit        \  60%  (Individual components)
           /____________________\
```

**Unit Testing Requirements**

- Every public method MUST have unit tests
- Tests MUST cover:
  - Happy path (normal operation)
  - Edge cases (empty input, maximum values)
  - Error conditions (exceptions, invalid input)
  - Boundary conditions (min/max values)
- Mock external dependencies
- Tests must be isolated and independent

**Integration Testing Requirements**

- Module interactions MUST be tested
- Database operations MUST be tested
- API endpoints MUST be tested
- File I/O operations MUST be tested
- Test data MUST be properly cleaned up

**UAT (User Acceptance Testing) Requirements**

- Critical business flows MUST be validated
- End-to-end scenarios from user perspective
- Cross-browser testing for frontend
- Performance under realistic load
- Accessibility compliance verification

### 4.3 Documentation Requirements

**Required Documentation by Component**

| Component | Required Documentation |
|-----------|------------------------|
| Python Module | Module docstring, README.md |
| Model Class | Class docstring, field descriptions |
| Public Method | Google-style docstring |
| Private Method | Inline comments for complexity |
| JavaScript Component | JSDoc comments |
| API Endpoint | OpenAPI/Swagger documentation |
| Configuration | Comments explaining purpose |
| Complex Algorithm | Detailed explanation with examples |

### 4.4 Performance Requirements

**Response Time Standards**

| Operation | Target | Maximum | Measurement |
|-----------|--------|---------|-------------|
| Page Load (Initial) | < 2s | < 4s | Browser timing |
| Page Load (Subsequent) | < 1s | < 2s | Browser timing |
| API Response | < 200ms | < 500ms | Server logs |
| Database Query | < 50ms | < 100ms | PostgreSQL logs |
| Report Generation | < 5s | < 10s | User timing |
| Batch Process | < 1min/1000 records | < 2min/1000 | Processing logs |

**Resource Usage Standards**

| Resource | Target | Maximum |
|----------|--------|---------|
| Memory per Request | < 100MB | < 200MB |
| CPU Usage (sustained) | < 50% | < 70% |
| Database Connections | < 20 | < 50 |
| Concurrent Users | 100+ | 200+ |

**N+1 Query Prevention**

All code MUST use `browse()` with prefetching or explicit `search()` with `read_group()` to prevent N+1 queries:

```python
# BAD: N+1 Query Problem
for order in self.env['sale.order'].search([]):
    for line in order.order_line:  # Query for each order!
        print(line.product_id.name)  # Query for each line!

# GOOD: Prefetching
orders = self.env['sale.order'].search([])
orders.mapped('order_line')  # Single query for all lines
for order in orders:
    for line in order.order_line:  # No additional queries
        print(line.product_id.name)

# GOOD: Explicit prefetching with context
orders = self.env['sale.order'].with_context(prefetch_fields=True).search([])
```

### 4.5 Security Requirements

**Security Review Checklist**

| Category | Requirement | Verification |
|----------|-------------|--------------|
| Input Validation | All user input validated | Code review |
| SQL Injection | ORM used for all queries | Pylint, Bandit |
| XSS | Output escaped in templates | Template review |
| CSRF | CSRF tokens on forms | Automated scan |
| Authentication | Proper access controls | Code review |
| Authorization | Record rules defined | Code review |
| Secrets | No hardcoded credentials | Git hooks |
| Logging | No sensitive data logged | Code review |
| File Upload | Type and size validation | Code review |
| Session | Secure session handling | Configuration review |

---

## 5. STATIC CODE ANALYSIS TOOLS

### 5.1 Pylint for Python

**Configuration: `.pylintrc`**

```ini
[MASTER]
# Python version
py-version=3.11

# Files to ignore
ignore=CVS,tests,test_*,migrations,static

# Pickle collected data for later comparisons
persistent=yes

# List of plugins (as comma separated values of python module names)
load-plugins=pylint_odoo

[MESSAGES CONTROL]
# Disable specific warnings
disable=C0103,  # invalid-name (too strict for short variables)
        R0903,  # too-few-public-methods
        R0913,  # too-many-arguments (common in Odoo)
        R0902,  # too-many-instance-attributes (models)
        W0613,  # unused-argument (common in Odoo methods)
        W0212,  # protected-access (Odoo internals)
        W0511,  # fixme (allow TODOs)
        C0114,  # missing-module-docstring (optional)
        C0115,  # missing-class-docstring (optional)
        C0116,  # missing-function-docstring (handled separately)
        R0801,  # duplicate-code (can be too strict)
        E1101,  # no-member (Odoo dynamic attributes)
        C0301,  # line-too-long (handled by black)
        W0640,  # cell-var-from-loop (false positives)

# Enable specific Odoo checks
enable=odoolint

[REPORTS]
# Set the output format
output-format=colorized

# Include message's id in output
msg-template={path}:{line}: [{msg_id}({symbol}), {obj}] {msg}

# Reports to generate
reports=yes

[REFACTORING]
# Maximum number of nested blocks
max-nested-blocks=3

[BASIC]
# Regular expression for argument names
argument-rgx=[a-z_][a-z0-9_]{0,30}$

# Regular expression for variable names
variable-rgx=[a-z_][a-z0-9_]{0,30}$

# Regular expression for constant names
const-rgx=(([A-Z_][A-Z0-9_]*)|(__.*__))$

# Good variable names
good-names=i,j,k,ex,Run,_,id,uid,cr,env,self,cls,logger

# Bad variable names
bad-names=foo,bar,baz,toto,tutu,tata

[FORMAT]
# Maximum number of characters on a single line
max-line-length=100

# Maximum number of lines in a module
max-module-lines=1000

# String used as indentation unit
indent-string='    '
indent-after-paren=4

[SIMILARITIES]
# Minimum lines number of a similarity
min-similarity-lines=4

# Ignore comments when computing similarities
ignore-comments=yes

# Ignore docstrings when computing similarities
ignore-docstrings=yes

# Ignore imports when computing similarities
ignore-imports=yes

[TYPECHECK]
# List of module names for which member attributes should not be checked
ignored-modules=odoo,odoo.api,odoo.fields,odoo.models,odoo.exceptions,odoo.tools,odoo.http,odoo.sql_db

# List of class names for which member attributes should not be checked
ignored-classes=odoo.api.Environment,odoo.models.Model,odoo.fields.Field,SQL_CURSOR

[DESIGN]
# Maximum number of arguments for function / method
max-args=7

# Maximum number of locals for function / method body
max-locals=20

# Maximum number of return / yield for function / method body
max-returns=6

# Maximum number of statements in function / method body
max-statements=50

# Maximum number of parents for a class
max-parents=7

# Maximum number of attributes for a class
max-attributes=15

# Minimum number of public methods for a class
min-public-methods=0

# Maximum number of public methods for a class
max-public-methods=20

[IMPORTS]
# Allow wildcard imports from modules
allow-wildcard-with-all=no

# Analyse import fallback blocks
analyse-fallback-blocks=no

[CLASSES]
# List of method names used to declare (i.e. assign) instance attributes
defining-attr-methods=__init__,setUp,__new__

# List of member names to be considered as protected
protected-access=super,
```

**Running Pylint**

```bash
# Install pylint and pylint-odoo
pip install pylint pylint-odoo

# Run on single file
pylint --rcfile=.pylintrc addons/smart_distribution/models/inventory.py

# Run on entire module
pylint --rcfile=.pylintrc addons/smart_distribution/

# Run with specific output format
pylint --output-format=json --rcfile=.pylintrc addons/smart_distribution/ > pylint_report.json

# Generate HTML report
pylint --output-format=html --rcfile=.pylintrc addons/smart_distribution/ > pylint_report.html
```

### 5.2 ESLint for JavaScript

**Configuration: `.eslintrc.json`**

```json
{
  "env": {
    "browser": true,
    "es2022": true,
    "node": true,
    "qunit": true
  },
  "extends": [
    "eslint:recommended",
    "plugin:jsdoc/recommended"
  ],
  "globals": {
    "odoo": "readonly",
    "owl": "readonly",
    "$": "readonly",
    "jQuery": "readonly",
    "QWeb": "readonly",
    "py": "readonly"
  },
  "parserOptions": {
    "ecmaVersion": 2022,
    "sourceType": "module"
  },
  "plugins": [
    "jsdoc"
  ],
  "rules": {
    // Error Prevention
    "no-unused-vars": ["error", { 
      "vars": "all", 
      "args": "after-used",
      "argsIgnorePattern": "^_",
      "varsIgnorePattern": "^_"
    }],
    "no-undef": "error",
    "no-console": ["warn", { "allow": ["error", "warn"] }],
    "no-debugger": "error",
    "no-alert": "error",
    "no-eval": "error",
    "no-implied-eval": "error",
    "no-new-func": "error",
    "no-script-url": "error",
    "no-unsafe-negation": "error",
    "valid-typeof": "error",
    
    // Best Practices
    "eqeqeq": ["error", "always", { "null": "ignore" }],
    "curly": ["error", "all"],
    "default-case": "error",
    "default-case-last": "error",
    "default-param-last": "error",
    "dot-notation": "error",
    "no-caller": "error",
    "no-case-declarations": "error",
    "no-else-return": ["error", { "allowElseIf": false }],
    "no-empty-function": ["error", { "allow": ["constructors"] }],
    "no-empty-pattern": "error",
    "no-eq-null": "off",
    "no-extend-native": "error",
    "no-extra-bind": "error",
    "no-extra-label": "error",
    "no-fallthrough": "error",
    "no-floating-decimal": "error",
    "no-global-assign": "error",
    "no-implicit-coercion": ["error", { "allow": ["!!"] }],
    "no-implicit-globals": "error",
    "no-invalid-this": "error",
    "no-iterator": "error",
    "no-labels": "error",
    "no-lone-blocks": "error",
    "no-loop-func": "error",
    "no-magic-numbers": ["warn", { 
      "ignore": [0, 1, -1],
      "ignoreArrayIndexes": true,
      "enforceConst": true,
      "detectObjects": false
    }],
    "no-multi-spaces": "error",
    "no-multi-str": "error",
    "no-new": "error",
    "no-new-wrappers": "error",
    "no-octal": "error",
    "no-octal-escape": "error",
    "no-proto": "error",
    "no-redeclare": "error",
    "no-return-assign": ["error", "always"],
    "no-return-await": "error",
    "no-script-url": "error",
    "no-self-assign": "error",
    "no-self-compare": "error",
    "no-sequences": "error",
    "no-throw-literal": "error",
    "no-unmodified-loop-condition": "error",
    "no-unused-expressions": "error",
    "no-unused-labels": "error",
    "no-useless-call": "error",
    "no-useless-catch": "error",
    "no-useless-concat": "error",
    "no-useless-escape": "error",
    "no-useless-return": "error",
    "no-void": "error",
    "no-with": "error",
    "prefer-promise-reject-errors": "error",
    "radix": "error",
    "require-await": "error",
    "wrap-iife": ["error", "inside"],
    "yoda": ["error", "never"],
    
    // Variables
    "no-delete-var": "error",
    "no-label-var": "error",
    "no-shadow": ["error", { 
      "builtinGlobals": true,
      "hoist": "functions",
      "allow": ["resolve", "reject", "done", "cb", "callback"]
    }],
    "no-shadow-restricted-names": "error",
    "no-undef-init": "error",
    "no-undefined": "off",
    "no-use-before-define": ["error", { "functions": false, "classes": true }],
    
    // Stylistic Issues
    "array-bracket-newline": ["error", "consistent"],
    "array-bracket-spacing": ["error", "never"],
    "array-element-newline": ["error", "consistent"],
    "block-spacing": ["error", "always"],
    "brace-style": ["error", "1tbs", { "allowSingleLine": true }],
    "comma-dangle": ["error", "only-multiline"],
    "comma-spacing": ["error", { "before": false, "after": true }],
    "comma-style": ["error", "last"],
    "computed-property-spacing": ["error", "never"],
    "consistent-this": ["error", "self"],
    "eol-last": ["error", "always"],
    "func-call-spacing": ["error", "never"],
    "func-names": ["error", "as-needed"],
    "func-style": ["error", "declaration", { "allowArrowFunctions": true }],
    "function-call-argument-newline": ["error", "consistent"],
    "function-paren-newline": ["error", "consistent"],
    "indent": ["error", 4, {
      "SwitchCase": 1,
      "VariableDeclarator": 1,
      "outerIIFEBody": 1,
      "MemberExpression": 1,
      "FunctionDeclaration": { "parameters": 1, "body": 1 },
      "FunctionExpression": { "parameters": 1, "body": 1 },
      "CallExpression": { "arguments": 1 },
      "ArrayExpression": 1,
      "ObjectExpression": 1,
      "ImportDeclaration": 1,
      "flatTernaryExpressions": false,
      "ignoreComments": false
    }],
    "key-spacing": ["error", { "beforeColon": false, "afterColon": true }],
    "keyword-spacing": ["error", { "before": true, "after": true }],
    "linebreak-style": ["error", "unix"],
    "lines-around-comment": ["error", {
      "beforeBlockComment": true,
      "afterBlockComment": false,
      "beforeLineComment": true,
      "afterLineComment": false,
      "allowBlockStart": true,
      "allowBlockEnd": true,
      "allowObjectStart": true,
      "allowObjectEnd": true,
      "allowArrayStart": true,
      "allowArrayEnd": true
    }],
    "lines-between-class-members": ["error", "always", { "exceptAfterSingleLine": true }],
    "max-depth": ["error", 3],
    "max-len": ["error", {
      "code": 100,
      "tabWidth": 4,
      "comments": 120,
      "ignorePattern": "^\\s*\\*|^\\s*//|\\s*console\\.",
      "ignoreUrls": true,
      "ignoreStrings": true,
      "ignoreTemplateLiterals": true,
      "ignoreRegExpLiterals": true
    }],
    "max-lines": ["warn", { "max": 500, "skipBlankLines": true, "skipComments": true }],
    "max-lines-per-function": ["warn", { "max": 50, "skipBlankLines": true, "skipComments": true }],
    "max-nested-callbacks": ["error", 3],
    "max-params": ["error", 4],
    "max-statements": ["warn", 30],
    "max-statements-per-line": ["error", { "max": 1 }],
    "multiline-comment-style": ["error", "starred-block"],
    "new-cap": ["error", { "newIsCap": true, "capIsNew": false }],
    "new-parens": "error",
    "newline-per-chained-call": ["error", { "ignoreChainWithDepth": 2 }],
    "no-array-constructor": "error",
    "no-bitwise": "error",
    "no-continue": "off",
    "no-inline-comments": "off",
    "no-lonely-if": "error",
    "no-mixed-operators": "error",
    "no-mixed-spaces-and-tabs": "error",
    "no-multi-assign": "error",
    "no-multiple-empty-lines": ["error", { "max": 2, "maxEOF": 1 }],
    "no-negated-condition": "warn",
    "no-nested-ternary": "error",
    "no-new-object": "error",
    "no-plusplus": ["error", { "allowForLoopAfterthoughts": true }],
    "no-restricted-syntax": ["error", "WithStatement"],
    "no-tabs": "error",
    "no-ternary": "off",
    "no-trailing-spaces": "error",
    "no-underscore-dangle": "off",
    "no-unneeded-ternary": ["error", { "defaultAssignment": false }],
    "no-whitespace-before-property": "error",
    "nonblock-statement-body-position": ["error", "beside"],
    "object-curly-newline": ["error", { "consistent": true }],
    "object-curly-spacing": ["error", "always"],
    "object-property-newline": ["error", { "allowAllPropertiesOnSameLine": true }],
    "one-var": ["error", "never"],
    "one-var-declaration-per-line": ["error", "always"],
    "operator-assignment": ["error", "always"],
    "operator-linebreak": ["error", "after", { "overrides": { "?": "before", ":": "before" } }],
    "padded-blocks": ["error", "never"],
    "padding-line-between-statements": [
      "error",
      { "blankLine": "always", "prev": "directive", "next": "*" },
      { "blankLine": "always", "prev": ["const", "let", "var"], "next": "*" },
      { "blankLine": "any", "prev": ["const", "let", "var"], "next": ["const", "let", "var"] },
      { "blankLine": "always", "prev": "block-like", "next": "*" },
      { "blankLine": "always", "prev": "expression", "next": "block-like" },
      { "blankLine": "always", "prev": "block-like", "next": "expression" },
      { "blankLine": "always", "prev": "function", "next": "*" },
      { "blankLine": "always", "prev": "*", "next": "function" }
    ],
    "prefer-exponentiation-operator": "error",
    "prefer-object-spread": "error",
    "quote-props": ["error", "consistent-as-needed"],
    "quotes": ["error", "single", { "avoidEscape": true, "allowTemplateLiterals": true }],
    "semi": ["error", "always"],
    "semi-spacing": ["error", { "before": false, "after": true }],
    "semi-style": ["error", "last"],
    "sort-keys": "off",
    "sort-vars": "off",
    "space-before-blocks": "error",
    "space-before-function-paren": ["error", {
      "anonymous": "always",
      "named": "never",
      "asyncArrow": "always"
    }],
    "space-in-parens": ["error", "never"],
    "space-infix-ops": "error",
    "space-unary-ops": ["error", { "words": true, "nonwords": false }],
    "spaced-comment": ["error", "always", { "exceptions": ["-", "+"], "block": { "balanced": true } }],
    "switch-colon-spacing": ["error", { "after": true, "before": false }],
    "template-tag-spacing": ["error", "never"],
    "unicode-bom": ["error", "never"],
    "wrap-regex": "off",
    
    // JSDoc
    "jsdoc/require-jsdoc": ["warn", {
      "require": {
        "FunctionDeclaration": true,
        "MethodDefinition": true,
        "ClassDeclaration": true,
        "ArrowFunctionExpression": false,
        "FunctionExpression": false
      }
    }],
    "jsdoc/require-description": "warn",
    "jsdoc/require-param": "warn",
    "jsdoc/require-param-description": "warn",
    "jsdoc/require-param-type": "warn",
    "jsdoc/require-returns": "warn",
    "jsdoc/require-returns-description": "warn",
    "jsdoc/require-returns-type": "warn"
  },
  "overrides": [
    {
      "files": ["*.test.js", "*.spec.js", "tests/**/*.js"],
      "rules": {
        "no-magic-numbers": "off",
        "max-lines-per-function": "off",
        "max-statements": "off"
      }
    }
  ]
}
```

**Running ESLint**

```bash
# Install ESLint and plugins
npm install --save-dev eslint eslint-plugin-jsdoc

# Run on single file
npx eslint addons/smart_distribution/static/src/js/inventory_component.js

# Run on entire module
npx eslint addons/smart_distribution/static/src/js/

# Run with fix option
npx eslint --fix addons/smart_distribution/static/src/js/

# Generate JSON report
npx eslint --format json addons/smart_distribution/static/src/js/ > eslint_report.json

# Generate HTML report (requires eslint-formatter-html)
npx eslint --format html -o eslint_report.html addons/smart_distribution/static/src/js/
```

### 5.3 Pre-commit Hooks

**Configuration: `.pre-commit-config.yaml`**

```yaml
# Pre-commit configuration for Smart Distribution ERP
# Version: 1.0
# This file MUST be at the repository root

default_stages: [commit]
minimum_pre_commit_version: '2.15.0'

repos:
  # General file checks
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.5.0
    hooks:
      # File sanity checks
      - id: check-added-large-files
        name: Check for large files
        args: ['--maxkb=1000']
        stages: [commit]
      
      - id: check-case-conflict
        name: Check for case conflicts
        stages: [commit]
      
      - id: check-merge-conflict
        name: Check for merge conflict markers
        stages: [commit]
      
      - id: check-symlinks
        name: Check symlinks point to something
        stages: [commit]
      
      - id: destroyed-symlinks
        name: Detect destroyed symlinks
        stages: [commit]
      
      # File type checks
      - id: check-json
        name: Validate JSON syntax
        stages: [commit]
      
      - id: check-toml
        name: Validate TOML syntax
        stages: [commit]
      
      - id: check-yaml
        name: Validate YAML syntax
        args: ['--unsafe']
        stages: [commit]
      
      - id: check-xml
        name: Validate XML syntax
        stages: [commit]
      
      # Code quality checks
      - id: end-of-file-fixer
        name: Fix end of files
        stages: [commit]
      
      - id: trailing-whitespace
        name: Trim trailing whitespace
        args: ['--markdown-linebreak-ext=md']
        stages: [commit]
      
      - id: mixed-line-ending
        name: Fix line endings
        args: ['--fix=lf']
        stages: [commit]
      
      - id: fix-byte-order-marker
        name: Fix BOM in files
        stages: [commit]
      
      # Security checks
      - id: detect-private-key
        name: Detect private keys
        stages: [commit]
      
      - id: detect-aws-credentials
        name: Detect AWS credentials
        args: ['--allow-missing-credentials']
        stages: [commit]

  # Python code formatting - Black
  - repo: https://github.com/psf/black
    rev: 23.12.1
    hooks:
      - id: black
        name: Black Python code formatter
        language_version: python3.11
        args:
          - --line-length=100
          - --target-version=py311
          - --skip-string-normalization
        files: \.py$
        stages: [commit]

  # Python import sorting - isort
  - repo: https://github.com/PyCQA/isort
    rev: 5.13.2
    hooks:
      - id: isort
        name: isort Python import sorter
        args:
          - --profile=black
          - --line-length=100
          - --multi-line=3
          - --trailing-comma
          - --force-grid-wrap=0
          - --use-parentheses
          - --ensure-newline-before-comments
        files: \.py$
        stages: [commit]

  # Python linting - Pylint
  - repo: local
    hooks:
      - id: pylint
        name: Pylint Python linter
        entry: pylint
        language: system
        types: [python]
        args:
          - --rcfile=.pylintrc
          - --fail-under=8.0
          - --output-format=colorized
        files: ^(addons|custom)/.*\.py$
        stages: [commit]
        require_serial: true

  # Python type checking - MyPy
  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.8.0
    hooks:
      - id: mypy
        name: MyPy type checker
        additional_dependencies:
          - types-PyYAML
          - types-requests
          - types-python-dateutil
        args:
          - --ignore-missing-imports
          - --follow-imports=silent
          - --show-error-codes
          - --strict-optional
        files: ^(addons|custom)/.*\.py$
        stages: [commit]

  # Python security checks - Bandit
  - repo: https://github.com/PyCQA/bandit
    rev: 1.7.6
    hooks:
      - id: bandit
        name: Bandit security linter
        args:
          - -c
          - bandit.yaml
          - -ll
          - -ii
        files: ^(addons|custom)/.*\.py$
        exclude: 
          (?x)^(
            .*tests?/.*|
            .*/tests/.*|
            .*test_.*\.py$
          )
        stages: [commit]

  # Python dependency security - Safety
  - repo: https://github.com/Lucas-C/pre-commit-hooks-safety
    rev: v1.3.2
    hooks:
      - id: python-safety-dependencies-check
        name: Safety dependency checker
        files: requirements.*\.txt$
        stages: [commit]

  # JavaScript/ESLint
  - repo: https://github.com/pre-commit/mirrors-eslint
    rev: v9.0.0-alpha.0
    hooks:
      - id: eslint
        name: ESLint JavaScript linter
        additional_dependencies:
          - eslint@8.56.0
          - eslint-plugin-jsdoc@46.9.1
        args:
          - --fix
          - --max-warnings=10
        files: \.(js|mjs|cjs)$
        exclude: 
          (?x)^(
            .*/lib/.*|
            .*/dist/.*|
            .*/static/lib/.*
          )
        stages: [commit]

  # XML formatting
  - repo: local
    hooks:
      - id: xml-formatter
        name: XML formatter
        entry: xmllint --format -
        language: system
        files: \.xml$
        stages: [commit]

  # Odoo-specific checks
  - repo: https://github.com/OCA/odoo-pre-commit-hooks
    rev: v0.0.29
    hooks:
      - id: oca-checks-odoo-module
        name: OCA Odoo module checks
        args:
          - --disable=xml-deprecated-data-node
        files: ^addons/.*$
        stages: [commit]

  # Commit message validation
  - repo: https://github.com/commitizen-tools/commitizen
    rev: v3.13.0
    hooks:
      - id: commitizen
        name: Commit message validator
        stages: [commit-msg]

  # Secret scanning - GitLeaks
  - repo: https://github.com/zricethezav/gitleaks
    rev: v8.18.1
    hooks:
      - id: gitleaks
        name: GitLeaks secret scanner
        stages: [commit]

  # Dockerfile linting - Hadolint
  - repo: https://github.com/hadolint/hadolint
    rev: v2.12.0
    hooks:
      - id: hadolint
        name: Hadolint Dockerfile linter
        stages: [commit]

  # Markdown linting
  - repo: https://github.com/igorshubovych/markdownlint-cli
    rev: v0.38.0
    hooks:
      - id: markdownlint
        name: Markdown linter
        args:
          - --fix
          - --config=.markdownlint.json
        files: \.md$
        stages: [commit]

  # SQL linting
  - repo: https://github.com/sqlfluff/sqlfluff
    rev: 2.3.5
    hooks:
      - id: sqlfluff-lint
        name: SQLFluff SQL linter
        additional_dependencies:
          - dbt-postgres
        stages: [commit]

# Local hooks configuration
# For custom checks specific to this project
ci:
  autofix_commit_msg: |
    [pre-commit.ci] auto fixes from pre-commit.com hooks

    for more information, see https://pre-commit.ci
  autofix_prs: true
  autoupdate_branch: ''
  autoupdate_commit_msg: '[pre-commit.ci] pre-commit autoupdate'
  autoupdate_schedule: weekly
  skip: []
  submodules: false
```

**Setting Up Pre-commit**

```bash
# Install pre-commit
pip install pre-commit

# Install the git hook scripts
pre-commit install

# Install commit-msg hook for commit message validation
pre-commit install --hook-type commit-msg

# Run against all files (initial setup)
pre-commit run --all-files

# Run specific hook
pre-commit run pylint

# Skip pre-commit for a commit (emergency only)
git commit -m "EMERGENCY: Fix critical bug" --no-verify

# Update hooks to latest versions
pre-commit autoupdate
```

### 5.4 SonarQube Integration

**SonarQube Configuration**

If SonarQube is available, configure the following:

**`sonar-project.properties`**

```properties
# SonarQube Configuration for Smart Distribution ERP
# Version: 1.0

# Project identification
sonar.projectKey=smart-distribution-erp
sonar.projectName=Smart Distribution ERP
sonar.projectVersion=1.0.0

# Source directories
sonar.sources=addons/smart_distribution
sonar.tests=addons/smart_distribution/tests

# Language specific settings
sonar.python.version=3.11
sonar.javascript.file.suffixes=.js
sonar.xml.file.suffixes=.xml

# Exclusions
sonar.exclusions=\
  **/migrations/**,\
  **/static/lib/**,\
  **/tests/**,\
  **/test_*.py,\
  **/__pycache__/**,\
  **/*.min.js,\
  **/node_modules/**

# Coverage reports
sonar.python.coverage.reportPaths=coverage.xml
sonar.javascript.lcov.reportPaths=coverage/lcov.info

# Pylint report
sonar.python.pylint.reportPath=pylint-report.txt

# Duplication settings
sonar.cpd.exclusions=\
  **/tests/**

# Quality Gate
# These thresholds should match the project's quality targets
sonar.qualitygate.wait=true
```

**Quality Gate Configuration**

| Metric | Operator | Value |
|--------|----------|-------|
| Coverage | is less than | 80% |
| Duplicated Lines | is greater than | 3% |
| Maintainability Rating | is worse than | A |
| Reliability Rating | is worse than | A |
| Security Rating | is worse than | A |
| Security Hotspots Reviewed | is less than | 100% |
| Blocker Issues | is greater than | 0 |
| Critical Issues | is greater than | 0 |

### 5.5 Running Analysis Locally

**IDE Integration**

**VS Code Extensions**

```json
// .vscode/extensions.json
{
  "recommendations": [
    "ms-python.python",
    "ms-python.pylint",
    "ms-python.black-formatter",
    "ms-vscode.vscode-typescript-next",
    "dbaeumer.vscode-eslint",
    "esbenp.prettier-vscode",
    "ms-python.isort",
    "njpwerner.autodocstring",
    "ms-python.mypy-type-checker",
    "sonarsource.sonarlint-vscode"
  ]
}
```

**VS Code Settings**

```json
// .vscode/settings.json
{
  "python.analysis.typeCheckingMode": "basic",
  "python.analysis.autoImportCompletions": true,
  "python.linting.enabled": true,
  "python.linting.pylintEnabled": true,
  "python.linting.pylintPath": "pylint",
  "python.linting.pylintArgs": ["--rcfile=.pylintrc"],
  "python.formatting.provider": "black",
  "python.formatting.blackPath": "black",
  "python.formatting.blackArgs": ["--line-length=100"],
  "python.sortImports.path": "isort",
  "python.sortImports.args": ["--profile=black"],
  "editor.formatOnSave": true,
  "editor.codeActionsOnSave": {
    "source.organizeImports": true
  },
  "eslint.workingDirectories": [
    "./addons/smart_distribution"
  ],
  "eslint.validate": [
    "javascript",
    "javascriptreact"
  ],
  "eslint.format.enable": true,
  "javascript.format.enable": false,
  "typescript.format.enable": false
}
```

**Makefile Targets for Analysis**

```makefile
# Makefile for code quality tasks
# Smart Distribution ERP

.PHONY: lint lint-python lint-js format format-python format-js test coverage clean

# Default target
all: lint test

# Linting targets
lint: lint-python lint-js

lint-python:
	@echo "Running Pylint on Python files..."
	pylint --rcfile=.pylintrc addons/smart_distribution/ --output-format=colorized
	@echo "Running Bandit security checks..."
	bandit -r addons/smart_distribution/ -f screen
	@echo "Running MyPy type checks..."
	mypy addons/smart_distribution/ --ignore-missing-imports

lint-js:
	@echo "Running ESLint on JavaScript files..."
	npx eslint addons/smart_distribution/static/src/js/ --ext .js

# Formatting targets
format: format-python format-js

format-python:
	@echo "Formatting Python files with Black..."
	black addons/smart_distribution/ --line-length=100
	@echo "Sorting imports with isort..."
	isort addons/smart_distribution/ --profile=black

format-js:
	@echo "Formatting JavaScript files..."
	npx eslint addons/smart_distribution/static/src/js/ --ext .js --fix

# Testing targets
test:
	@echo "Running all tests..."
	python -m pytest addons/smart_distribution/tests/ -v --tb=short

test-coverage:
	@echo "Running tests with coverage..."
	python -m pytest addons/smart_distribution/tests/ \
		--cov=addons/smart_distribution \
		--cov-report=html \
		--cov-report=term-missing \
		--cov-fail-under=90

# Coverage report
coverage:
	@echo "Generating coverage report..."
	coverage html
	@echo "Coverage report generated at htmlcov/index.html"

# Security scanning
security:
	@echo "Running security scans..."
	bandit -r addons/smart_distribution/ -f json -o bandit-report.json
	safety check -r requirements.txt --json --output safety-report.json
	@echo "Security reports generated"

# Clean generated files
clean:
	rm -rf htmlcov/
	rm -rf .coverage
	rm -rf .pytest_cache/
	rm -rf __pycache__/
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	rm -f pylint-report.txt
	rm -f bandit-report.json
	rm -f safety-report.json

# Pre-commit hooks
pre-commit:
	pre-commit run --all-files

# Full quality check
quality: format lint test-coverage security
	@echo "Full quality check complete"
```

---

## 6. CODE COVERAGE REQUIREMENTS

### 6.1 Coverage Targets

**Minimum Coverage Requirements**

| Component | Target | Minimum | Critical Paths |
|-----------|--------|---------|----------------|
| Python Models | 95% | 90% | 100% |
| Python Controllers | 90% | 85% | 100% |
| Python Utilities | 90% | 85% | 95% |
| Python Services | 92% | 90% | 100% |
| JavaScript Components | 85% | 80% | 95% |
| JavaScript Services | 85% | 80% | 95% |
| XML Views | N/A | N/A | Manual testing |

**Critical Paths Requiring 100% Coverage**

1. Order processing workflows
2. Inventory transaction posting
3. Financial transaction recording
4. User authentication and authorization
5. Data import/export operations
6. API endpoints handling sensitive data
7. Batch processing operations

### 6.2 Coverage Measurement

**Python Coverage with pytest-cov**

```ini
# .coveragerc - Coverage configuration for Python
[run]
source = addons/smart_distribution
branch = True
parallel = True
omit = 
    */tests/*
    */test_*.py
    */migrations/*
    */__pycache__/*
    */static/lib/*
    */data/*.xml
    setup.py

[report]
exclude_lines =
    pragma: no cover
    def __repr__
    def __str__
    raise AssertionError
    raise NotImplementedError
    if __name__ == .__main__.:
    if TYPE_CHECKING:
    class .*\(Protocol\):
    @(abc\.)?abstractmethod
    @(typing\.)?overload

precision = 2
show_missing = True
skip_covered = False
sort = Cover

# Fail under threshold
fail_under = 90

[html]
directory = htmlcov
title = Smart Distribution ERP Coverage Report

[xml]
output = coverage.xml
```

**Running Coverage**

```bash
# Run tests with coverage
python -m pytest addons/smart_distribution/tests/ \
    --cov=addons/smart_distribution \
    --cov-report=term-missing \
    --cov-report=html \
    --cov-report=xml

# Run with branch coverage
python -m pytest addons/smart_distribution/tests/ \
    --cov=addons/smart_distribution \
    --cov-branch

# Run coverage on specific module
python -m pytest addons/smart_distribution/tests/test_inventory.py \
    --cov=addons.smart_distribution.models.inventory

# Generate coverage badge
coverage-badge -o coverage.svg
```

**JavaScript Coverage with Jest**

```javascript
// jest.config.js - Jest configuration for JavaScript testing
module.exports = {
    testEnvironment: 'jsdom',
    
    // Test file patterns
    testMatch: [
        '**/static/src/tests/**/*.test.js',
        '**/static/src/tests/**/*.spec.js'
    ],
    
    // Setup files
    setupFilesAfterEnv: [
        '<rootDir>/static/src/tests/setup.js'
    ],
    
    // Module name mapping for Odoo paths
    moduleNameMapper: {
        '^@smart_distribution/(.*)$': '<rootDir>/static/src/$1',
        '^@owl$': '<rootDir>/static/lib/owl/owl.js'
    },
    
    // Coverage configuration
    collectCoverageFrom: [
        'static/src/js/**/*.js',
        'static/src/components/**/*.js',
        '!static/src/js/main.js',
        '!**/node_modules/**',
        '!**/tests/**',
        '!**/*.test.js',
        '!**/*.spec.js'
    ],
    
    coverageThreshold: {
        global: {
            branches: 80,
            functions: 80,
            lines: 80,
            statements: 80
        },
        './static/src/components/**/*.js': {
            branches: 85,
            functions: 85,
            lines: 85,
            statements: 85
        }
    },
    
    coverageDirectory: 'coverage',
    coverageReporters: ['text', 'text-summary', 'lcov', 'html'],
    
    // Transform configuration
    transform: {
        '^.+\\.js$': 'babel-jest'
    },
    
    // Ignore patterns
    testPathIgnorePatterns: [
        '/node_modules/',
        '/static/lib/'
    ],
    
    // Verbose output
    verbose: true,
    
    // Clear mocks between tests
    clearMocks: true,
    
    // Restore mocks after each test
    restoreMocks: true
};
```

**Running JavaScript Coverage**

```bash
# Run tests with coverage
npm test -- --coverage

# Run with specific coverage reporter
npm test -- --coverage --coverageReporters=text-summary

# Run coverage on specific file
npm test -- --testPathPattern=InventoryComponent --coverage

# Update snapshots and run coverage
npm test -- --coverage --updateSnapshot
```

### 6.3 Coverage Reporting

**Coverage Report Structure**

```
coverage/
├── html/
│   ├── index.html          # Main coverage dashboard
│   ├── addons/
│   │   └── smart_distribution/
│   │       ├── models/
│   │       ├── controllers/
│   │       └── services/
├── xml/
│   └── coverage.xml        # CI/CD integration
├── lcov/
│   ├── lcov.info           # SonarQube integration
│   └── lcov-report/        # HTML LCOV report
└── badges/
    └── coverage.svg        # README badge
```

**Coverage Badge Generation**

```bash
# Install coverage-badge
pip install coverage-badge

# Generate badge
coverage-badge -o coverage.svg

# Generate with specific style
coverage-badge -o coverage.svg -f -l "Smart Distribution ERP" -q
```

### 6.4 Coverage Gates

**Pull Request Coverage Gate**

```yaml
# GitHub Actions workflow snippet for coverage gate
- name: Check Code Coverage
  run: |
    python -m pytest addons/smart_distribution/tests/ \
      --cov=addons/smart_distribution \
      --cov-report=xml \
      --cov-fail-under=90
  
- name: Comment Coverage Report
  uses: 5monkeys/cobertura-action@master
  with:
    path: coverage.xml
    repo_token: ${{ secrets.GITHUB_TOKEN }}
    minimum_coverage: 90
    fail_below_threshold: true
    show_missing: true
    show_branch: true
```

**Coverage Regression Prevention**

```bash
#!/bin/bash
# coverage-check.sh - Compare coverage between branches

BASE_COVERAGE=$(cat base_coverage.txt)
CURRENT_COVERAGE=$(cat coverage.txt)

if (( $(echo "$CURRENT_COVERAGE < $BASE_COVERAGE" | bc -l) )); then
    echo "ERROR: Coverage decreased from $BASE_COVERAGE% to $CURRENT_COVERAGE%"
    exit 1
fi

echo "Coverage maintained: $CURRENT_COVERAGE% (was $BASE_COVERAGE%)"
```

### 6.5 Coverage Exclusions

**Files/Directories Excluded from Coverage**

| Category | Pattern | Reason |
|----------|---------|--------|
| Test Files | `test_*.py`, `*_test.py` | Test code doesn't need coverage |
| Migration Scripts | `migrations/*.py` | One-time execution scripts |
| External Libraries | `static/lib/*` | Third-party code |
| Configuration | `__manifest__.py`, `setup.py` | Configuration only |
| Data Files | `data/*.xml`, `demo/*.xml` | Static data definitions |
| Auto-generated | `__pycache__/*` | Generated files |
| Protocol Classes | `typing.Protocol` | Abstract definitions |
| Abstract Methods | `@abstractmethod` | To be implemented |
| Debug/Utility | `if __name__ == '__main__':` | Development utilities |
| String Representations | `__repr__`, `__str__` | Debug helpers |
| Not Implemented | `raise NotImplementedError` | Placeholder methods |

**Coverage Exemption Process**

If a file requires coverage exemption:

1. Add `# pragma: no cover` comment for specific lines
2. Add to `.coveragerc` `omit` section for entire files
3. Document justification in PR description
4. Requires Tech Lead approval

---

## 7. CONTINUOUS INTEGRATION QUALITY GATES

### 7.1 CI Pipeline Overview

**GitHub Actions Workflow Architecture**

```yaml
# .github/workflows/quality-gates.yml
name: Quality Gates

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main, develop]

jobs:
  # Gate 1: Code Quality
  code-quality:
    name: Code Quality Checks
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run pre-commit
        uses: pre-commit/action@v3.0.0

  # Gate 2: Security Scanning
  security-scan:
    name: Security Scanning
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run Bandit
        run: bandit -r addons/ -f json -o bandit-report.json
      - name: Run Safety
        run: safety check -r requirements.txt
      - name: Run GitLeaks
        uses: gitleaks/gitleaks-action@v2

  # Gate 3: Testing
  test:
    name: Test Suite
    runs-on: ubuntu-latest
    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_PASSWORD: postgres
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
    steps:
      - uses: actions/checkout@v4
      - name: Run Tests
        run: pytest addons/smart_distribution/tests/

  # Gate 4: Coverage
  coverage:
    name: Coverage Gate
    runs-on: ubuntu-latest
    needs: test
    steps:
      - name: Check Coverage
        run: |
          coverage report --fail-under=90

  # Gate 5: Build Verification
  build:
    name: Build Verification
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Build Docker Image
        run: docker build -t smart-distribution:test .
```

### 7.2 Automated Tests Gate

**Test Execution Requirements**

```yaml
# .github/workflows/tests.yml
name: Automated Tests

on: [push, pull_request]

jobs:
  python-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python 3.11
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Cache pip dependencies
        uses: actions/cache@v3
        with:
          path: ~/.cache/pip
          key: ${{ runner.os }}-pip-${{ hashFiles('**/requirements.txt') }}
      
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
          pip install -r requirements-test.txt
      
      - name: Run unit tests
        run: |
          python -m pytest addons/smart_distribution/tests/unit/ \
            -v --tb=short \
            --junitxml=junit-unit.xml
      
      - name: Run integration tests
        run: |
          python -m pytest addons/smart_distribution/tests/integration/ \
            -v --tb=short \
            --junitxml=junit-integration.xml
        env:
          DATABASE_URL: postgresql://postgres:postgres@localhost:5432/test
      
      - name: Upload test results
        uses: actions/upload-artifact@v3
        if: always()
        with:
          name: test-results
          path: junit-*.xml
      
      - name: Publish Test Report
        uses: mikepenz/action-junit-report@v4
        if: always()
        with:
          report_paths: 'junit-*.xml'
          fail_on_failure: true
```

**Test Result Requirements**

| Test Type | Required Pass Rate | Max Duration |
|-----------|-------------------|--------------|
| Unit Tests | 100% | 5 minutes |
| Integration Tests | 100% | 15 minutes |
| E2E Tests | 100% | 30 minutes |
| Smoke Tests | 100% | 2 minutes |

### 7.3 Code Coverage Gate

```yaml
# .github/workflows/coverage.yml
name: Coverage Gate

on: [pull_request]

jobs:
  coverage:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Run tests with coverage
        run: |
          python -m pytest addons/smart_distribution/tests/ \
            --cov=addons/smart_distribution \
            --cov-report=xml \
            --cov-report=term-missing
      
      - name: Check backend coverage threshold
        run: |
          COVERAGE=$(coverage report | grep TOTAL | awk '{print $4}' | tr -d '%')
          if (( $(echo "$COVERAGE < 90" | bc -l) )); then
            echo "Backend coverage $COVERAGE% is below 90% threshold"
            exit 1
          fi
          echo "Backend coverage: $COVERAGE% ✓"
      
      - name: Upload coverage to Codecov
        uses: codecov/codecov-action@v3
        with:
          file: ./coverage.xml
          flags: unittests
          name: codecov-umbrella
          fail_ci_if_error: true
      
      - name: Comment PR with coverage
        uses: 5monkeys/cobertura-action@master
        with:
          path: coverage.xml
          minimum_coverage: 90
          fail_below_threshold: true
          show_missing: true
```

### 7.4 Security Scanning Gate

```yaml
# .github/workflows/security.yml
name: Security Gate

on: [push, pull_request]

jobs:
  security-scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      # Python Security - Bandit
      - name: Run Bandit Security Scan
        run: |
          bandit -r addons/smart_distribution/ \
            -f json \
            -o bandit-report.json \
            -ll \
            --exclude ./tests,./test_*.py
      
      - name: Check Bandit Results
        run: |
          CRITICAL=$(cat bandit-report.json | jq '.results | map(select(.issue_severity == "CRITICAL")) | length')
          HIGH=$(cat bandit-report.json | jq '.results | map(select(.issue_severity == "HIGH")) | length')
          if [ $CRITICAL -gt 0 ] || [ $HIGH -gt 0 ]; then
            echo "Security vulnerabilities found!"
            cat bandit-report.json | jq '.results[] | select(.issue_severity == "CRITICAL" or .issue_severity == "HIGH")'
            exit 1
          fi
      
      # Dependency Security - Safety
      - name: Run Safety Check
        run: |
          safety check -r requirements.txt --json --output safety-report.json
      
      - name: Check Safety Results
        run: |
          VULNS=$(cat safety-report.json | jq '.vulnerabilities | length')
          if [ $VULNS -gt 0 ]; then
            echo "Dependency vulnerabilities found!"
            cat safety-report.json | jq '.vulnerabilities'
            exit 1
          fi
      
      # Secret Scanning - GitLeaks
      - name: Run GitLeaks
        uses: gitleaks/gitleaks-action@v2
        with:
          config-path: .gitleaks.toml
      
      # Snyk Scan
      - name: Run Snyk to check for vulnerabilities
        uses: snyk/actions/python@master
        env:
          SNYK_TOKEN: ${{ secrets.SNYK_TOKEN }}
        with:
          args: --severity-threshold=high
      
      # OWASP Dependency Check
      - name: OWASP Dependency Check
        uses: dependency-check/Dependency-Check_Action@main
        with:
          project: 'Smart Distribution ERP'
          path: '.'
          format: 'JSON'
          args: >
            --enableRetired
```

**Security Gate Thresholds**

| Severity | Threshold | Action |
|----------|-----------|--------|
| Critical | 0 | Block merge |
| High | 0 | Block merge |
| Medium | ≤ 2 | Warning, must address in next release |
| Low | ≤ 5 | Track in security backlog |

### 7.5 Code Quality Gate

```yaml
# .github/workflows/code-quality.yml
name: Code Quality Gate

on: [pull_request]

jobs:
  pylint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Run Pylint
        run: |
          pylint --rcfile=.pylintrc addons/smart_distribution/ \
            --output-format=text \
            --fail-under=8.0
      
      - name: Generate Pylint Report
        run: |
          pylint --rcfile=.pylintrc addons/smart_distribution/ \
            --output-format=json > pylint-report.json
      
      - name: Upload Pylint Report
        uses: actions/upload-artifact@v3
        with:
          name: pylint-report
          path: pylint-report.json

  eslint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20'
      
      - name: Install dependencies
        run: npm ci
      
      - name: Run ESLint
        run: |
          npx eslint addons/smart_distribution/static/src/js/ \
            --format json \
            --output-file eslint-report.json
      
      - name: Check ESLint Results
        run: |
          ERRORS=$(cat eslint-report.json | jq '[.[].errorCount] | add')
          if [ $ERRORS -gt 0 ]; then
            echo "ESLint errors found: $ERRORS"
            exit 1
          fi
```

**Quality Gate Metrics**

| Metric | Target | Warning | Failure |
|--------|--------|---------|---------|
| Pylint Score | ≥ 9.0 | < 8.5 | < 8.0 |
| ESLint Errors | 0 | > 0 | > 5 |
| ESLint Warnings | ≤ 10 | > 10 | > 25 |
| Duplicate Code | 0% | > 2% | > 5% |
| Code Smells | 0 High/Critical | > 0 | > 5 |

### 7.6 Gate Failure Handling

**Failure Notification**

```yaml
- name: Notify on Failure
  if: failure()
  uses: 8398a7/action-slack@v3
  with:
    status: ${{ job.status }}
    channel: '#erp-ci-alerts'
    fields: repo,message,commit,author,action,eventName,ref,workflow
  env:
    SLACK_WEBHOOK_URL: ${{ secrets.SLACK_WEBHOOK_URL }}
```

**Failure Response Procedures**

| Gate Failure | Immediate Action | Resolution Time |
|--------------|------------------|-----------------|
| Test Failure | Block merge | Must fix before merge |
| Coverage Below Threshold | Block merge | Add tests or get exception |
| Security Vulnerability | Block merge + Alert security team | Must fix immediately |
| Lint Error | Block merge | Fix code style |
| Build Failure | Block merge | Fix build issues |

---

## 8. TESTING STANDARDS

### 8.1 Unit Testing Standards

**Test File Structure**

```
addons/smart_distribution/
├── models/
│   ├── inventory.py
│   └── product.py
├── controllers/
│   └── api.py
├── services/
│   └── inventory_service.py
└── tests/
    ├── __init__.py
    ├── common.py                    # Shared test utilities
    ├── test_inventory.py            # Test inventory models
    ├── test_product.py              # Test product models
    ├── test_api.py                  # Test controllers
    ├── test_inventory_service.py    # Test services
    └── fixtures/                    # Test data fixtures
        ├── inventory_data.py
        └── product_data.py
```

**Test Class Structure**

```python
# tests/test_inventory.py
"""Unit tests for inventory management module.

This module contains comprehensive tests for inventory models,
including receipt, adjustment, and reporting functionality.
"""

from odoo.tests import TransactionCase, tagged
from odoo.exceptions import ValidationError, UserError
from odoo.tools import mute_logger

from .common import SmartDistributionCommon


@tagged('post_install', '-at_install', 'inventory')
class TestInventoryReceipt(SmartDistributionCommon):
    """Test cases for inventory receipt operations.
    
    This test class covers:
    - Normal receipt processing
    - Partial receipts
    - Receipt with lot/serial tracking
    - Receipt validation and error cases
    """
    
    @classmethod
    def setUpClass(cls):
        """Set up test data shared across all test methods."""
        super().setUpClass()
        
        # Create test data
        cls.warehouse = cls.env['stock.warehouse'].create({
            'name': 'Test Warehouse',
            'code': 'TST'
        })
        
        cls.product = cls.env['product.product'].create({
            'name': 'Test Product',
            'type': 'product',
            'tracking': 'none'
        })
        
        cls.partner = cls.env['res.partner'].create({
            'name': 'Test Supplier'
        })
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        super().setUp()
        self.initial_quantity = 100
    
    # -------------------------------------------------------------------------
    # Happy Path Tests
    # -------------------------------------------------------------------------
    
    def test_receipt_creates_stock_move(self):
        """Test that receipt creates correct stock move.
        
        Scenario: Create receipt for 100 units
        Expected: Stock move created with correct quantity and location
        """
        # Arrange
        receipt = self._create_receipt(quantity=self.initial_quantity)
        
        # Act
        receipt.action_confirm()
        
        # Assert
        self.assertEqual(len(receipt.move_ids), 1)
        self.assertEqual(receipt.move_ids.quantity, self.initial_quantity)
        self.assertEqual(receipt.state, 'done')
    
    def test_receipt_updates_inventory_quantity(self):
        """Test that receipt updates product quantity.
        
        Scenario: Receive 100 units of product
        Expected: On-hand quantity increases by 100
        """
        # Arrange
        initial_qty = self.product.qty_available
        receipt = self._create_receipt(quantity=100)
        
        # Act
        receipt.action_confirm()
        
        # Assert
        self.assertEqual(
            self.product.qty_available,
            initial_qty + 100,
            "Product quantity should increase by receipt amount"
        )
    
    # -------------------------------------------------------------------------
    # Edge Case Tests
    # -------------------------------------------------------------------------
    
    def test_receipt_with_zero_quantity_raises_error(self):
        """Test that zero quantity receipt is rejected.
        
        Scenario: Attempt to create receipt with 0 quantity
        Expected: ValidationError raised
        """
        with self.assertRaises(ValidationError) as context:
            self._create_receipt(quantity=0)
        
        self.assertIn('quantity', str(context.exception).lower())
    
    def test_receipt_with_negative_quantity_raises_error(self):
        """Test that negative quantity receipt is rejected.
        
        Scenario: Attempt to create receipt with -10 quantity
        Expected: ValidationError raised
        """
        with self.assertRaises(ValidationError):
            self._create_receipt(quantity=-10)
    
    def test_receipt_with_fractional_quantity(self):
        """Test receipt with fractional quantity.
        
        Scenario: Receive 10.5 units
        Expected: Receipt processed correctly with decimal precision
        """
        receipt = self._create_receipt(quantity=10.5)
        receipt.action_confirm()
        
        self.assertEqual(receipt.move_ids.quantity, 10.5)
    
    # -------------------------------------------------------------------------
    # Error Case Tests
    # -------------------------------------------------------------------------
    
    @mute_logger('odoo.models')
    def test_receipt_without_warehouse_raises_error(self):
        """Test that receipt requires warehouse.
        
        Scenario: Create receipt without warehouse_id
        Expected: ValidationError raised
        """
        with self.assertRaises(ValidationError):
            self.env['stock.picking'].create({
                'partner_id': self.partner.id,
                'picking_type_id': self.env.ref('stock.picking_type_in').id,
                'move_ids': [(0, 0, {
                    'product_id': self.product.id,
                    'quantity': 10,
                })]
            })
    
    # -------------------------------------------------------------------------
    # Helper Methods
    # -------------------------------------------------------------------------
    
    def _create_receipt(self, quantity, product=None, warehouse=None):
        """Create a receipt picking for testing.
        
        Args:
            quantity: Quantity to receive
            product: Product to receive (defaults to cls.product)
            warehouse: Warehouse for receipt (defaults to cls.warehouse)
        
        Returns:
            stock.picking record
        """
        product = product or self.product
        warehouse = warehouse or self.warehouse
        
        return self.env['stock.picking'].create({
            'partner_id': self.partner.id,
            'picking_type_id': self.env.ref('stock.picking_type_in').id,
            'location_id': self.env.ref('stock.stock_location_suppliers').id,
            'location_dest_id': warehouse.lot_stock_id.id,
            'move_ids': [(0, 0, {
                'name': product.name,
                'product_id': product.id,
                'product_uom_qty': quantity,
                'quantity': quantity,
                'product_uom': product.uom_id.id,
                'location_id': self.env.ref('stock.stock_location_suppliers').id,
                'location_dest_id': warehouse.lot_stock_id.id,
            })]
        })
```

### 8.2 Integration Testing Standards

**Integration Test Structure**

```python
# tests/test_integration_inventory.py
"""Integration tests for inventory workflows.

Tests complete business flows involving multiple models
and external dependencies.
"""

from odoo.tests import HttpCase, tagged
from odoo.tools import mute_logger


@tagged('post_install', '-at_install', 'integration', 'inventory')
class TestInventoryWorkflowIntegration(HttpCase):
    """Integration tests for inventory management workflows.
    
    These tests verify that multiple components work together
correctly across the full business process.
    """
    
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._setup_test_data()
    
    def test_complete_purchase_to_receipt_flow(self):
        """Test complete flow from PO to inventory receipt.
        
        Flow:
        1. Create purchase order
        2. Confirm PO
        3. Receive goods
        4. Verify inventory updated
        5. Create vendor bill
        6. Verify accounting entries
        """
        # Step 1: Create PO
        po = self._create_purchase_order()
        self.assertEqual(po.state, 'draft')
        
        # Step 2: Confirm PO
        po.button_confirm()
        self.assertEqual(po.state, 'purchase')
        
        # Step 3: Receive goods
        picking = po.picking_ids[0]
        picking.move_ids.quantity = 10
        picking.button_validate()
        self.assertEqual(picking.state, 'done')
        
        # Step 4: Verify inventory
        qty = sum(po.order_line.mapped('product_id.qty_available'))
        self.assertGreater(qty, 0)
        
        # Step 5 & 6: Accounting verification
        self._verify_accounting_entries(po)
    
    def test_inventory_adjustment_affects_financial_reports(self):
        """Test that inventory adjustments impact financial reports.
        
        Verifies the integration between inventory operations
        and financial reporting.
        """
        # Create and validate adjustment
        adjustment = self._create_inventory_adjustment()
        adjustment.action_validate()
        
        # Generate financial report
        report = self.env['account.financial.html.report'].create({
            'name': 'Test Report',
            'line_ids': [(0, 0, {
                'name': 'Inventory Value',
                'code': 'INV_VAL',
                'domain': [('account_id.internal_type', '=', 'other')]
            })]
        })
        
        # Verify adjustment is reflected
        values = report.get_lines(self.env.context)
        self.assertTrue(any('adjustment' in str(v).lower() for v in values))
```

### 8.3 Test Naming Conventions

**Test Method Naming Pattern**

```
test_<unit>_<scenario>_<expected_result>
test_<action>_<condition>_<outcome>
```

**Examples**

```python
# Good names - clear and descriptive
def test_calculate_total_with_valid_items_returns_sum(self): ...
def test_calculate_total_with_empty_list_returns_zero(self): ...
def test_process_payment_with_insufficient_funds_raises_error(self): ...
def test_create_order_with_invalid_customer_logs_warning(self): ...
def test_update_inventory_concurrent_modification_detects_conflict(self): ...

# Bad names - unclear purpose
def test1(self): ...
def test_inventory(self): ...
def test_stuff(self): ...
def test_works(self): ...
```

### 8.4 Test Data Management

**Factory Pattern for Test Data**

```python
# tests/factories.py
"""Test data factories for Smart Distribution ERP.

Provides consistent, configurable test data generation.
"""

import random
import string
from datetime import datetime, timedelta


class ProductFactory:
    """Factory for creating test products."""
    
    _sequence = 0
    
    @classmethod
    def create(cls, env, **kwargs):
        """Create a product with sensible defaults."""
        cls._sequence += 1
        
        defaults = {
            'name': f'Test Product {cls._sequence}',
            'type': 'product',
            'categ_id': env.ref('product.product_category_all').id,
            'tracking': 'none',
            'list_price': 100.0,
            'standard_price': 50.0,
        }
        defaults.update(kwargs)
        
        return env['product.product'].create(defaults)
    
    @classmethod
    def create_batch(cls, env, count=5, **kwargs):
        """Create multiple products."""
        return [cls.create(env, **kwargs) for _ in range(count)]


class PartnerFactory:
    """Factory for creating test partners."""
    
    _sequence = 0
    
    @classmethod
    def create(cls, env, partner_type='customer', **kwargs):
        """Create a partner with type-specific defaults."""
        cls._sequence += 1
        
        defaults = {
            'name': f'Test {partner_type.title()} {cls._sequence}',
            'is_company': False,
            'email': f'test{cls._sequence}@example.com',
        }
        
        if partner_type == 'customer':
            defaults['customer_rank'] = 1
        elif partner_type == 'supplier':
            defaults['supplier_rank'] = 1
        
        defaults.update(kwargs)
        return env['res.partner'].create(defaults)
```

**Test Data Cleanup**

```python
# tests/common.py
from odoo.tests import TransactionCase


class SmartDistributionCommon(TransactionCase):
    """Base test class with automatic cleanup."""
    
    def setUp(self):
        super().setUp()
        self._test_records = []
    
    def tearDown(self):
        """Clean up test records after each test."""
        # Unlink in reverse order to handle dependencies
        for record in reversed(self._test_records):
            if record.exists():
                try:
                    record.unlink()
                except Exception as e:
                    self.env.cr.rollback()
        super().tearDown()
    
    def _track_record(self, record):
        """Track record for cleanup."""
        self._test_records.append(record)
        return record
```

### 8.5 Mock and Stub Usage

**When to Mock**

| Scenario | Approach | Example |
|----------|----------|---------|
| External API calls | Mock responses | Payment gateway, shipping APIs |
| Email sending | Mock send method | `mail.mail.create` |
| File system operations | Mock file operations | Report generation |
| Time-dependent logic | Freeze time | Expiration checks, scheduling |
| Random values | Mock random | Reference number generation |
| Database queries | Use test cursor | Complex aggregations |

**Mocking Examples**

```python
from unittest.mock import patch, MagicMock, Mock
from freezegun import freeze_time


class TestWithMocking(SmartDistributionCommon):
    """Demonstrates proper mocking techniques."""
    
    @patch('odoo.addons.smart_distribution.models.inventory.requests.post')
    def test_sync_with_external_api_uses_mock_response(self, mock_post):
        """Test external API integration with mocked response."""
        # Arrange
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'status': 'success'}
        mock_post.return_value = mock_response
        
        # Act
        result = self.env['inventory.sync'].action_sync()
        
        # Assert
        mock_post.assert_called_once()
        self.assertEqual(result['status'], 'success')
    
    @patch.object(InventoryModel, '_send_notification_email')
    def test_inventory_low_triggers_notification(self, mock_send):
        """Test notification is triggered without sending actual email."""
        mock_send.return_value = True
        
        # Act
        self.env['stock.warehouse.orderpoint'].action_reorder()
        
        # Assert
        mock_send.assert_called()
    
    @freeze_time('2024-01-15 10:00:00')
    def test_promotion_expiration_with_frozen_time(self):
        """Test time-sensitive logic with frozen time."""
        promotion = self.env['sale.promotion'].create({
            'name': 'Test Promotion',
            'end_date': '2024-01-15 23:59:59'
        })
        
        # Should still be valid at 10:00
        self.assertTrue(promotion.is_active)
        
        # Advance time
        with freeze_time('2024-01-16 00:00:00'):
            self.assertFalse(promotion.is_active)
```

### 8.6 Test Organization

**Test Tags and Categories**

```python
# Use tags to organize and selectively run tests

@tagged('fast')                          # Quick unit tests
@tagged('slow')                          # Long-running tests
@tagged('integration')                   # Integration tests
@tagged('post_install', '-at_install')   # Run after module install
@tagged('inventory')                     # Inventory module tests
@tagged('critical')                      # Critical path tests
@tagged('flaky')                         # Known unstable tests
```

**Running Tests Selectively**

```bash
# Run only fast tests
python -m pytest -m fast

# Skip slow tests
python -m pytest -m "not slow"

# Run only inventory tests
python -m pytest -m inventory

# Run critical path tests
python -m pytest -m critical

# Run specific test file
python -m pytest addons/smart_distribution/tests/test_inventory.py

# Run specific test class
python -m pytest addons/smart_distribution/tests/test_inventory.py::TestInventoryReceipt

# Run specific test method
python -m pytest addons/smart_distribution/tests/test_inventory.py::TestInventoryReceipt::test_receipt_creates_stock_move

# Run with verbose output
python -m pytest -v --tb=short

# Run with detailed failure info
python -m pytest -v --tb=long
```

---

## 9. DOCUMENTATION REQUIREMENTS

### 9.1 Code Comments

**When to Comment**

| Situation | Action | Example |
|-----------|--------|---------|
| Complex algorithm | Add explanation | `# Using weighted average for cost calculation` |
| Non-obvious workaround | Explain why | `# Workaround: Odoo ORM limitation with X` |
| Business rule | Document rationale | `# Per business rule: max discount is 20%` |
| API quirk | Document behavior | `# Note: This API returns None on timeout` |
| Performance optimization | Explain trade-off | `# Cache result to avoid N+1 query` |
| Security measure | Explain protection | `# Validate to prevent SQL injection` |

**Comment Quality Guidelines**

```python
# GOOD: Explains WHY, not what
# Calculate weighted average cost to comply with accounting standards
# that require cost smoothing during inflation periods.
avg_cost = total_value / total_quantity

# BAD: States the obvious
# Divide total_value by total_quantity
avg_cost = total_value / total_quantity

# GOOD: Documents edge case handling
# When quantity is zero, return zero to avoid division by zero
# which would raise ZeroDivisionError and break reports.
if quantity == 0:
    return 0.0

# BAD: Just describes the code
# Check if quantity equals zero
if quantity == 0:
    return 0.0
```

### 9.2 Docstrings

**Google Style Docstrings**

```python
def calculate_inventory_value(
    self,
    product_ids: list[int],
    date: datetime | None = None,
    location_id: int | None = None
) -> dict[int, float]:
    """Calculate total inventory value for specified products.

    Computes the total value of inventory on hand using the
    product's cost method (FIFO, LIFO, or average). Optionally
    filters by date and location.

    Args:
        product_ids: List of product IDs to calculate value for.
        date: As-of date for valuation. Defaults to current date.
        location_id: Specific location to consider. If None,
            considers all internal locations.

    Returns:
        Dictionary mapping product_id to total value.
        Returns empty dict if no products found.

    Raises:
        ValidationError: If any product_id is invalid.
        UserError: If valuation method is not configured.

    Example:
        >>> values = self.calculate_inventory_value(
        ...     product_ids=[1, 2, 3],
        ...     date=datetime(2024, 1, 1),
        ...     location_id=5
        ... )
        >>> print(values)
        {1: 1500.0, 2: 2300.0, 3: 0.0}

    Note:
        This method performs multiple database queries. Consider
        using it within a batch operation for large datasets.

    See Also:
        - :meth:`get_stock_move_value` for individual move valuation
        - :meth:`get_inventory_report` for full report generation
    """
    # Implementation here
```

**Class Docstrings**

```python
class InventoryValuationReport(models.Model):
    """Generate inventory valuation reports with multiple costing methods.

    This model provides comprehensive inventory valuation reporting
    supporting FIFO, LIFO, and weighted average costing methods.
    It integrates with the accounting module to ensure accurate
    financial reporting.

    Attributes:
        _name: Model identifier 'inventory.valuation.report'
        _description: Human-readable model description
        _inherit: Inherits from 'report.base'

    Example:
        >>> report = env['inventory.valuation.report'].create({
        ...     'date_from': '2024-01-01',
        ...     'date_to': '2024-01-31',
        ...     'warehouse_ids': [(6, 0, [1, 2])]
        ... })
        >>> report.generate()
        >>> print(report.total_value)
        150000.0

    Note:
        Large date ranges may result in slow report generation.
        Consider using the async generation option for periods
        longer than 3 months.
    """

    _name = 'inventory.valuation.report'
    _description = 'Inventory Valuation Report'
    _inherit = 'report.base'

    # Field definitions with inline documentation
    date_from = fields.Date(
        string='Start Date',
        required=True,
        help='Beginning of reporting period. Must be before date_to.'
    )
```

### 9.3 Module Documentation

**README.md Template**

```markdown
# Smart Distribution: Inventory Module

## Overview

The Inventory module provides comprehensive inventory management
capabilities for the Smart Distribution ERP system, including:

- Multi-warehouse inventory tracking
- Automated reorder point management
- Lot and serial number tracking
- Inventory valuation (FIFO, LIFO, Average)
- Physical inventory adjustments
- Stock movement history

## Installation

```bash
# Install module via Odoo CLI
./odoo-bin -i smart_distribution_inventory -d your_database

# Or install via Odoo UI
Apps > Smart Distribution Inventory > Install
```

## Configuration

### Warehouses

1. Navigate to Inventory > Configuration > Warehouses
2. Create warehouses for each physical location
3. Configure locations hierarchy (zones, bins)

### Product Configuration

1. Set tracking method (None, Lot, Serial)
2. Configure valuation method on product category
3. Define reorder rules

### Automated Actions

The module provides the following automated actions:

| Action | Frequency | Description |
|--------|-----------|-------------|
| Check reorder points | Every 4 hours | Generate purchase proposals |
| Update valuation | Daily | Recalculate inventory values |
| Clean old quants | Weekly | Archive zero-quantity records |

## Usage

### Receiving Inventory

1. Create Purchase Order
2. Validate receipt when goods arrive
3. Enter lot/serial numbers if tracked
4. Confirm receipt to update inventory

### Inventory Adjustments

1. Create Physical Inventory document
2. Enter counted quantities
3. Validate to create adjustment moves
4. Review valuation impact

## API Reference

### Models

#### `stock.inventory`

Physical inventory adjustment document.

**Key Methods:**

- `action_start()`: Initialize inventory lines
- `action_validate()`: Confirm and create adjustments
- `action_cancel()`: Cancel draft inventory

### Controllers

#### `/api/v1/inventory/valuation`

Get current inventory valuation.

**Request:**
```json
{
  "product_ids": [1, 2, 3],
  "date": "2024-01-15",
  "location_id": 5
}
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "1": {"quantity": 100, "value": 5000.0},
    "2": {"quantity": 50, "value": 2500.0}
  }
}
```

## Testing

```bash
# Run module tests
python -m pytest addons/smart_distribution_inventory/tests/ -v

# Run with coverage
python -m pytest --cov=smart_distribution_inventory
```

## Changelog

### 1.1.0 (2024-01-15)
- Added support for weighted average costing
- Improved reorder point calculation performance
- Fixed issue with negative quantity validation

### 1.0.0 (2024-01-01)
- Initial release

## License

This module is licensed under LGPL-3.
```

### 9.4 API Documentation

**API Endpoint Documentation**

```python
class InventoryAPI(http.Controller):
    """API endpoints for inventory operations.
    
    Provides REST-style endpoints for external systems
to interact with inventory data.
    """
    
    @http.route('/api/v1/inventory/quantity', type='json', auth='user')
    def get_quantity(self, product_id, location_id=None, **kwargs):
        """Get current on-hand quantity for a product.

        Returns the current available quantity, optionally filtered
        by location. Considers reserved quantities in the calculation.

        Args:
            product_id (int): ID of the product to query.
            location_id (int, optional): Specific location. If not
                provided, aggregates across all internal locations.

        Returns:
            dict: Response containing quantity information.
            
            Success response format:
            {
                'status': 'success',
                'data': {
                    'product_id': 1,
                    'location_id': 5,
                    'on_hand': 100.0,
                    'reserved': 20.0,
                    'available': 80.0,
                    'unit_of_measure': 'Units'
                }
            }
            
            Error response format:
            {
                'status': 'error',
                'error_code': 'PRODUCT_NOT_FOUND',
                'message': 'Product with ID 999 not found'
            }

        Raises:
            HTTPException: 401 for authentication errors,
                          403 for permission errors.

        Example:
            Request:
            {
                'jsonrpc': '2.0',
                'method': 'call',
                'params': {
                    'product_id': 1,
                    'location_id': 5
                }
            }
            
            Response:
            {
                'jsonrpc': '2.0',
                'result': {
                    'status': 'success',
                    'data': {...}
                }
            }

        Permissions Required:
            - stock.group_stock_user (read inventory)
            - stock.group_stock_manager (all locations)

        Rate Limit:
            100 requests per minute per user.

        Version History:
            1.0.0: Initial release
            1.1.0: Added unit_of_measure in response
        """
        # Implementation here
```

---

## 10. QUALITY METRICS AND REPORTING

### 10.1 Key Quality Metrics

**Primary Quality KPIs**

| Metric | Target | Frequency | Owner |
|--------|--------|-----------|-------|
| Code Coverage | ≥ 90% | Per build | QA Lead |
| Defect Density | ≤ 2/1000 LOC | Per release | QA Lead |
| Review Turnaround | ≤ 24 hours | Daily | Tech Lead |
| CI Pass Rate | ≥ 98% | Weekly | DevOps |
| Technical Debt Ratio | ≤ 5% | Monthly | Tech Lead |
| Security Vulnerabilities | 0 Critical/High | Per build | Security Lead |
| Test Flakiness | ≤ 2% | Weekly | QA Lead |

**Metric Definitions**

```python
# Defect Density Calculation
def calculate_defect_density(defects, lines_of_code):
    """
    Defect Density = (Number of Defects / Lines of Code) * 1000
    
    Defects are classified as:
    - Critical: Production outages, data loss
    - Major: Significant functionality impaired
    - Minor: Cosmetic issues, edge cases
    
    Only Critical and Major defects are counted.
    """
    return (defects / lines_of_code) * 1000

# Technical Debt Ratio
def calculate_technical_debt_ratio(remediation_cost, development_cost):
    """
    TDR = (Remediation Cost / Development Cost) * 100
    
    - Remediation Cost: Time to fix all code smells
    - Development Cost: Time to develop current codebase
    
    Target: < 5% (manageable)
    Warning: 5-10% (needs attention)
    Critical: > 10% (refactor needed)
    """
    return (remediation_cost / development_cost) * 100

# Test Flakiness
def calculate_test_flakiness(unstable_tests, total_tests):
    """
    Flakiness = (Unstable Tests / Total Tests) * 100
    
    Unstable test: Fails ≥ 10% of runs without code changes
    """
    return (unstable_tests / total_tests) * 100
```

### 10.2 Quality Dashboards

**Weekly Quality Dashboard**

```markdown
# Quality Dashboard - Week of 2024-01-15

## Build Health
| Metric | Current | Target | Trend |
|--------|---------|--------|-------|
| Build Success Rate | 97% | 98% | ↓ |
| Avg Build Duration | 12 min | 15 min | ↓ |
| Failed Builds | 2 | 0 | ↑ |

## Code Coverage
| Component | Coverage | Target | Trend |
|-----------|----------|--------|-------|
| Backend | 91.2% | 90% | ↑ |
| Frontend | 82.5% | 80% | → |
| API | 88.0% | 90% | ↑ |

## Code Quality
| Metric | Current | Target | Status |
|--------|---------|--------|--------|
| Pylint Score | 9.2/10 | 8.0 | ✓ |
| ESLint Errors | 0 | 0 | ✓ |
| Code Smells | 12 | < 20 | ✓ |
| Duplications | 1.2% | < 3% | ✓ |

## Security
| Severity | Count | Status |
|----------|-------|--------|
| Critical | 0 | ✓ |
| High | 0 | ✓ |
| Medium | 2 | Watch |
| Low | 5 | Track |

## Review Metrics
| Metric | Current | Target |
|--------|---------|--------|
| Open PRs | 8 | < 10 |
| Avg Review Time | 18 hours | < 24 hours |
| PRs Aged > 3 Days | 1 | 0 |

## Action Items
1. [ ] Investigate 2 failed builds (@DevOps)
2. [ ] Address medium security findings (@Security)
3. [ ] Reduce API coverage gap (@Backend Team)
```

### 10.3 Quality Reviews

**Weekly Quality Review Meeting**

**Agenda Template:**

```markdown
# Quality Review Meeting - [Date]

## Attendees
- [ ] QA Lead
- [ ] Tech Lead
- [ ] DevOps Lead
- [ ] Team Representatives

## 1. Metrics Review (10 min)
- [ ] Build health
- [ ] Coverage trends
- [ ] Quality scores
- [ ] Security status

## 2. Incident Review (15 min)
- [ ] Production issues this week
- [ ] Root cause analysis
- [ ] Preventive measures

## 3. Process Review (10 min)
- [ ] Review cycle times
- [ ] Blocker analysis
- [ ] Tool effectiveness

## 4. Technical Debt (10 min)
- [ ] New debt items
- [ ] Debt reduction progress
- [ ] Refactoring priorities

## 5. Action Items (5 min)
- [ ] Assign owners and deadlines
- [ ] Review previous actions

## Decisions Made
1. 
2. 

## Action Items
| Item | Owner | Due Date | Status |
|------|-------|----------|--------|
| | | | |
```

### 10.4 Continuous Improvement

**Quality Improvement Process**

```
┌─────────────────────────────────────────────────────────────────┐
│              CONTINUOUS IMPROVEMENT CYCLE                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐          │
│  │   MEASURE   │───→│   ANALYZE   │───→│   IMPROVE   │          │
│  │             │    │             │    │             │          │
│  │ • Collect   │    │ • Identify  │    │ • Implement │          │
│  │   metrics   │    │   patterns  │    │   fixes     │          │
│  │ • Track     │    │ • Root      │    │ • Update    │          │
│  │   trends    │    │   cause     │    │   standards │          │
│  │ • Generate  │    │ • Prioritize│    │ • Train     │          │
│  │   reports   │    │   issues    │    │   team      │          │
│  └─────────────┘    └─────────────┘    └──────┬──────┘          │
│         ↑                                      │                 │
│         └──────────────────────────────────────┘                 │
│                                                                  │
│  Key Improvement Areas:                                          │
│  1. Review recurring defect types                                │
│  2. Update coding standards based on issues                      │
│  3. Enhance automated checks                                     │
│  4. Improve test coverage in weak areas                          │
│  5. Refactor high-complexity code                                │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

**Quality Improvement Triggers**

| Trigger | Threshold | Response |
|---------|-----------|----------|
| Coverage Drop | > 2% decrease | Immediate investigation |
| Build Failures | 3+ in 24 hours | Emergency team meeting |
| Security Finding | Critical/High severity | Stop-the-line fix |
| Review Backlog | PRs > 3 days old | Resource reallocation |
| Test Flakiness | > 5% unstable | Disable and fix tests |

---

## 11. APPENDICES

### Appendix A: Complete Code Review Checklist

**Pull Request Review Checklist**

```markdown
## PR Review Checklist - [Reviewer Name]
### PR: #[Number] - [Title]

### Pre-Review
- [ ] PR description is complete
- [ ] Related tickets are linked
- [ ] Changes are within scope
- [ ] No unrelated changes included

### Code Quality
- [ ] Follows coding standards
- [ ] Naming is clear and consistent
- [ ] Functions are appropriately sized
- [ ] No code duplication
- [ ] Complexity is reasonable
- [ ] No commented-out code
- [ ] No debug statements left in

### Functionality
- [ ] Implements requirements correctly
- [ ] Edge cases are handled
- [ ] Error handling is comprehensive
- [ ] Input validation is present
- [ ] No obvious bugs

### Testing
- [ ] Unit tests are provided
- [ ] Tests cover edge cases
- [ ] Tests are readable
- [ ] Test naming follows convention
- [ ] Coverage meets target
- [ ] All tests pass

### Security
- [ ] No SQL injection risks
- [ ] No XSS vulnerabilities
- [ ] Input is sanitized
- [ ] Access controls are correct
- [ ] No secrets in code

### Performance
- [ ] No N+1 queries
- [ ] Efficient data structures
- [ ] No unnecessary computations
- [ ] Caching considered

### Documentation
- [ ] Code is commented where needed
- [ ] Docstrings are present
- [ ] Complex logic is explained
- [ ] README updated if needed

### Odoo Specific
- [ ] Models extend correctly
- [ ] ORM is used properly
- [ ] Access rights defined
- [ ] Record rules present
- [ ] Migrations provided
- [ ] Manifest updated

### JavaScript/OWL (if applicable)
- [ ] Components are focused
- [ ] Props are validated
- [ ] State management is correct
- [ ] Event handling is proper
- [ ] Memory leaks prevented

### Final Review
- [ ] Reviewer understands the code
- [ ] Would feel confident maintaining this code
- [ ] Approval with confidence

**Reviewer Notes:**
```

### Appendix B: Pylint Configuration

See section 5.1 for the complete `.pylintrc` configuration.

**Quick Reference Commands:**

```bash
# Run with strict settings
pylint --rcfile=.pylintrc --fail-under=9.0 addons/

# Generate JSON report
pylint --rcfile=.pylintrc --output-format=json > pylint.json

# Check specific error types
pylint --disable=all --enable=E,W addons/

# Check only refactoring suggestions
pylint --disable=all --enable=R addons/
```

### Appendix C: ESLint Configuration

See section 5.2 for the complete `.eslintrc.json` configuration.

**Quick Reference Commands:**

```bash
# Run with fix
npx eslint --fix addons/

# Check specific rules
npx eslint --rule 'no-console:error' addons/

# Generate report
npx eslint --format compact addons/ > eslint.txt
```

### Appendix D: Pre-commit Configuration

See section 5.3 for the complete `.pre-commit-config.yaml` configuration.

**Additional Local Hooks:**

```yaml
# Add to .pre-commit-config.yaml for project-specific checks

- repo: local
  hooks:
    - id: odoo-manifest-check
      name: Check Odoo manifest
      entry: python scripts/check_manifest.py
      language: system
      files: __manifest__\.py$
      
    - id: test-naming-check
      name: Check test naming conventions
      entry: python scripts/check_test_names.py
      language: system
      files: test_.*\.py$
      
    - id: coverage-check
      name: Check coverage threshold
      entry: python scripts/check_coverage.py
      language: system
      pass_filenames: false
      always_run: true
```

### Appendix E: CI/CD Pipeline Configuration

**Complete GitHub Actions Workflow**

```yaml
# .github/workflows/main.yml
name: CI/CD Pipeline

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main, develop]

env:
  PYTHON_VERSION: '3.11'
  NODE_VERSION: '20'
  POSTGRES_VERSION: '15'

jobs:
  # Job 1: Code Quality
  quality:
    name: Code Quality
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: ${{ env.PYTHON_VERSION }}
      
      - name: Cache pre-commit
        uses: actions/cache@v3
        with:
          path: ~/.cache/pre-commit
          key: pre-commit|${{ env.PYTHON_VERSION }}|${{ hashFiles('.pre-commit-config.yaml') }}
      
      - name: Run pre-commit
        uses: pre-commit/action@v3.0.0

  # Job 2: Security Scan
  security:
    name: Security Scan
    runs-on: ubuntu-latest
    needs: quality
    steps:
      - uses: actions/checkout@v4
      
      - name: Run Bandit
        uses: PyCQA/bandit@main
        with:
          args: "-r addons/ -f json -o bandit-report.json"
      
      - name: Run Safety
        run: |
          pip install safety
          safety check -r requirements.txt
      
      - name: Run GitLeaks
        uses: gitleaks/gitleaks-action@v2

  # Job 3: Test Suite
  test:
    name: Tests (Python ${{ matrix.python }})
    runs-on: ubuntu-latest
    needs: quality
    strategy:
      matrix:
        python: ['3.11']
    services:
      postgres:
        image: postgres:${{ env.POSTGRES_VERSION }}
        env:
          POSTGRES_USER: odoo
          POSTGRES_PASSWORD: odoo
          POSTGRES_DB: odoo_test
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: ${{ matrix.python }}
      
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install -r requirements-test.txt
      
      - name: Run tests
        env:
          DB_HOST: localhost
          DB_PORT: 5432
          DB_USER: odoo
          DB_PASSWORD: odoo
        run: |
          pytest addons/smart_distribution/tests/ \
            -v --tb=short \
            --junitxml=junit.xml
      
      - name: Upload test results
        uses: actions/upload-artifact@v3
        if: always()
        with:
          name: test-results-${{ matrix.python }}
          path: junit.xml

  # Job 4: Coverage
  coverage:
    name: Coverage
    runs-on: ubuntu-latest
    needs: test
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: ${{ env.PYTHON_VERSION }}
      
      - name: Run coverage
        run: |
          pip install -r requirements.txt
          pip install pytest-cov
          pytest addons/smart_distribution/tests/ \
            --cov=addons/smart_distribution \
            --cov-report=xml \
            --cov-fail-under=90
      
      - name: Upload coverage
        uses: codecov/codecov-action@v3
        with:
          file: ./coverage.xml
          fail_ci_if_error: true

  # Job 5: Build
  build:
    name: Build
    runs-on: ubuntu-latest
    needs: [security, test, coverage]
    steps:
      - uses: actions/checkout@v4
      
      - name: Build Docker image
        run: |
          docker build -t smart-distribution:${{ github.sha }} .
      
      - name: Test Docker image
        run: |
          docker run --rm smart-distribution:${{ github.sha }} python -c "import odoo"

  # Job 6: Deploy (main branch only)
  deploy:
    name: Deploy to Staging
    runs-on: ubuntu-latest
    needs: build
    if: github.ref == 'refs/heads/main'
    environment:
      name: staging
      url: https://staging.smart-distribution.example.com
    steps:
      - name: Deploy
        run: |
          echo "Deploying to staging..."
          # Actual deployment commands here
```

### Appendix F: Test Templates

**Python Unit Test Template**

```python
# tests/test_<module>.py
"""Unit tests for <module_name>.

This module tests <description of functionality>.
"""

from odoo.tests import TransactionCase, tagged
from odoo.exceptions import ValidationError, UserError

from .common import SmartDistributionCommon


@tagged('post_install', '-at_install', '<module_tag>')
class Test<FeatureName>(SmartDistributionCommon):
    """Test cases for <feature description>.
    
    Covers:
    - <Test scenario 1>
    - <Test scenario 2>
    - <Test scenario 3>
    """
    
    @classmethod
    def setUpClass(cls):
        """Set up test data shared across all tests."""
        super().setUpClass()
        # Create shared test data
    
    def setUp(self):
        """Set up before each test."""
        super().setUp()
        # Test-specific setup
    
    # -------------------------------------------------------------------------
    # Happy Path Tests
    # -------------------------------------------------------------------------
    
    def test_<action>_<valid_condition>_<expected_result>(self):
        """Test <description>.
        
        Scenario: <What is being tested>
        Expected: <What should happen>
        """
        # Arrange
        
        # Act
        
        # Assert
    
    # -------------------------------------------------------------------------
    # Edge Case Tests
    # -------------------------------------------------------------------------
    
    def test_<action>_<edge_case>_<expected_result>(self):
        """Test <edge case description>."""
        pass
    
    # -------------------------------------------------------------------------
    # Error Case Tests
    # -------------------------------------------------------------------------
    
    def test_<action>_<invalid_condition>_raises_<error>(self):
        """Test that <invalid condition> raises <error>."""
        with self.assertRaises(ValidationError):
            pass
    
    # -------------------------------------------------------------------------
    # Helper Methods
    # -------------------------------------------------------------------------
    
    def _create_<entity>(self, **kwargs):
        """Create a <entity> for testing.
        
        Args:
            **kwargs: Override default values
        
        Returns:
            <Model> record
        """
        defaults = {
            # Default values
        }
        defaults.update(kwargs)
        return self.env['<model.name>'].create(defaults)
```

**JavaScript Component Test Template**

```javascript
// static/src/tests/<component_name>_tests.js
/** @odoo-module **/

import { getFixture, mount, click } from "@odoo/owl";
import { makeTestEnv } from "@web/../tests/helpers/mock_env";
import { registry } from "@web/core/registry";
import { <ComponentName> } from "@smart_distribution/js/<component_name>";

const { Component } = owl;

let target;

QUnit.module("Smart Distribution", (hooks) => {
    hooks.beforeEach(async () => {
        target = getFixture();
        
        // Set up test environment
        const env = await makeTestEnv();
        Component.env = env;
    });
    
    hooks.afterEach(() => {
        // Clean up
    });

    QUnit.module("<ComponentName>");

    QUnit.test("<component> renders correctly with valid props", async (assert) => {
        assert.expect(3);
        
        // Arrange
        const props = {
            // Valid props
        };
        
        // Act
        await mount(<ComponentName>, target, { props });
        
        // Assert
        assert.containsOnce(target, ".<component-class>", "Component rendered");
        assert.hasClass(target.querySelector(".<component-class>"), "<expected-class>");
        assert.strictEqual(
            target.querySelector(".<element>").textContent,
            "<expected-text>"
        );
    });

    QUnit.test("<component> handles <event> correctly", async (assert) => {
        assert.expect(1);
        
        // Arrange
        const props = {
            on<Event>: () => assert.step("<event>-handled")
        };
        await mount(<ComponentName>, target, { props });
        
        // Act
        await click(target, ".<trigger-element>");
        
        // Assert
        assert.verifySteps(["<event>-handled"]);
    });

    QUnit.test("<component> displays error state on <error-condition>", async (assert) => {
        assert.expect(2);
        
        // Arrange
        const props = {
            // Props that trigger error state
        };
        
        // Act
        await mount(<ComponentName>, target, { props });
        
        // Assert
        assert.hasClass(target.querySelector(".<component-class>"), "<error-class>");
        assert.containsOnce(target, ".<error-message>");
    });
});
```

**Integration Test Template**

```python
# tests/test_integration_<flow>.py
"""Integration tests for <business_flow>.

Tests the complete flow from <start> to <end>.
"""

from odoo.tests import HttpCase, tagged


@tagged('post_install', '-at_install', 'integration', '<module>')
class Test<FlowName>Integration(HttpCase):
    """Integration tests for <flow description>.
    
    Verifies that all components work together correctly:
    - <Component 1>
    - <Component 2>
    - <Component 3>
    """
    
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._setup_test_environment()
    
    def test_complete_<flow>_flow(self):
        """Test complete <flow> flow.
        
        Steps:
        1. <Step 1>
        2. <Step 2>
        3. <Step 3>
        
        Expected Result: <Outcome>
        """
        # Step 1
        result1 = self._execute_step_1()
        self.assertEqual(result1.state, '<expected_state>')
        
        # Step 2
        result2 = self._execute_step_2(result1)
        self.assertTrue(result2)
        
        # Step 3
        result3 = self._execute_step_3(result2)
        self._verify_final_state(result3)
    
    def _setup_test_environment(self):
        """Set up test data and environment."""
        pass
    
    def _execute_step_1(self):
        """Execute first step of the flow."""
        pass
    
    def _execute_step_2(self, previous_result):
        """Execute second step of the flow."""
        pass
    
    def _execute_step_3(self, previous_result):
        """Execute third step of the flow."""
        pass
    
    def _verify_final_state(self, result):
        """Verify the final state matches expectations."""
        pass
```

---

## Document References

### Related Documents
- FND-001: System Architecture Document
- FND-002: Security Architecture Guide
- FND-003: Development Environment Setup
- FND-004: Infrastructure Architecture

### External References
- [Odoo 19 Development Documentation](https://www.odoo.com/documentation/19.0/)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Python PEP 8 Style Guide](https://pep8.org/)
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html)
- [Conventional Commits](https://www.conventionalcommits.org/)

---

**END OF DOCUMENT**

*This document is a living document and will be updated as the project evolves. All team members are expected to follow these standards and contribute to their continuous improvement.*
