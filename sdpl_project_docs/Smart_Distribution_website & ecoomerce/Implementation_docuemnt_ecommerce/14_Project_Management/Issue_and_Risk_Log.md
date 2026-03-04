# Issue and Risk Log

## Smart Distribution D2C E-Commerce Project

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | PM-013-IRL |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Project Manager |
| **Status** | Active |

---

## 1. Overview

### 1.1 Purpose
This document tracks all issues and risks for the Smart Distribution D2C E-Commerce Project, providing a single source of truth for project impediments and uncertainties.

### 1.2 Definitions

| Term | Definition |
|------|------------|
| **Issue** | A current problem that is affecting the project (has occurred) |
| **Risk** | A future event that may affect the project (may occur) |
| **Action** | A task to address an issue or mitigate a risk |

---

## 2. Issue Log

### 2.1 Open Issues

| ID | Issue Description | Severity | Raised Date | Owner | Status | Target Date | Age (Days) |
|----|-------------------|----------|-------------|-------|--------|-------------|------------|
| I-001 | bKash API documentation not received | High | Feb 10 | PM | In Progress | Feb 17 | 6 |
| I-002 | Development laptop delivery delayed | Medium | Feb 12 | IT | In Progress | Feb 16 | 4 |
| I-003 | Product image assets incomplete | Medium | Feb 14 | Content | Open | Feb 21 | 2 |

### 2.2 Issue Details

#### I-001: bKash API Documentation Not Received

| Field | Details |
|-------|---------|
| **Issue ID** | I-001 |
| **Title** | bKash API documentation and sandbox access not received |
| **Severity** | High |
| **Category** | External Dependency |
| **Raised By** | Technical Lead |
| **Raised Date** | Feb 10, 2026 |
| **Owner** | Project Manager |
| **Status** | In Progress |
| **Target Resolution** | Feb 17, 2026 |

**Description:**
bKash payment gateway integration requires API documentation and sandbox credentials. Application submitted on Feb 5, but no response received yet. This impacts Sprint 4 planning (Payment integration).

**Impact:**
- Schedule: May delay payment integration by 1 week
- Sprint 4 at risk if not resolved by Feb 24

**Actions Taken:**
1. [Feb 10] Follow-up email sent to bKash partnership team
2. [Feb 12] Phone call made to account manager
3. [Feb 13] Escalated to Finance Director for contact leverage

**Next Actions:**
- [Feb 16] Visit bKash office if no response
- [Feb 17] Alternative: Begin with SSLCommerz first

**Resolution (when closed):**
[To be completed upon resolution]

---

#### I-002: Development Laptop Delivery Delayed

| Field | Details |
|-------|---------|
| **Issue ID** | I-002 |
| **Title** | Development laptop delivery delayed by vendor |
| **Severity** | Medium |
| **Category** | Resource |
| **Raised By** | Project Manager |
| **Raised Date** | Feb 12, 2026 |
| **Owner** | IT Manager |
| **Status** | In Progress |
| **Target Resolution** | Feb 16, 2026 |

**Description:**
Laptop order placed Jan 28 with 2-week delivery. Vendor now quoting Feb 20 delivery. Mobile developer starting Feb 23 needs machine ready.

**Impact:**
- Resource: Mobile developer may start without equipment
- Workaround: Use temporary machine

**Actions Taken:**
1. [Feb 12] Escalated to vendor management
2. [Feb 13] Sourced 1 laptop from IT pool as temporary

**Next Actions:**
- [Feb 16] Confirm delivery date or cancel order
- [Feb 16] Source alternative vendor if needed

---

#### I-003: Product Image Assets Incomplete

| Field | Details |
|-------|---------|
| **Issue ID** | I-003 |
| **Title** | Product images not ready for catalog import |
| **Severity** | Medium |
| **Category** | Content |
| **Raised By** | Business Analyst |
| **Raised Date** | Feb 14, 2026 |
| **Owner** | Marketing Manager |
| **Status** | Open |
| **Target Resolution** | Feb 21, 2026 |

**Description:**
Only 200 of 500 products have approved images. Need 300 more for catalog launch. Images must meet specs: 1200x1200px, white background, high quality.

**Impact:**
- Sprint 2 (Product Catalog) may have incomplete data
- Launch may proceed with partial catalog

**Actions Taken:**
1. [Feb 14] Image requirements document shared
2. [Feb 14] Priority list of top 300 products provided

**Next Actions:**
- [Feb 17] Photo shoot scheduled for 50 products
- [Feb 21] Review progress, adjust if needed

---

### 2.3 Closed Issues

| ID | Issue Description | Severity | Opened | Closed | Resolution | Days Open |
|----|-------------------|----------|--------|--------|------------|-----------|
| I-000 | Sample template issue | Low | Feb 1 | Feb 2 | Resolved | 1 |

### 2.4 Issue Severity Definitions

| Severity | Definition | Response Time | Escalation |
|----------|------------|---------------|------------|
| **Critical** | Project cannot proceed; immediate action required | 4 hours | Sponsor |
| **High** | Significant impact; resolution needed within days | 24 hours | PM |
| **Medium** | Moderate impact; resolution needed within week | 3 days | Team Lead |
| **Low** | Minor impact; resolution as time permits | 1 week | Team Lead |

### 2.5 Issue Status Definitions

| Status | Definition |
|--------|------------|
| **Open** | Issue identified, not yet being addressed |
| **In Progress** | Active work to resolve issue |
| **Pending** | Waiting for external input/action |
| **Resolved** | Solution implemented, pending verification |
| **Closed** | Verified resolved, documented |
| **Cancelled** | Issue no longer relevant |

---

## 3. Risk Log

### 3.1 Active Risks

| ID | Risk Description | Probability | Impact | Score | Owner | Status | Last Updated |
|----|------------------|-------------|--------|-------|-------|--------|--------------|
| R-001 | Payment gateway approval delays | High | High | 16 | PM | Active | Feb 10 |
| R-002 | ERP integration complexity | High | High | 16 | TL | Active | Feb 8 |
| R-003 | Scope creep | High | Medium | 12 | PM | Active | Feb 8 |
| R-004 | Mobile app store rejection | Medium | Medium | 9 | Mobile | Active | Feb 8 |
| R-005 | Third-party API changes | Medium | Medium | 9 | TL | Monitoring | Feb 8 |
| R-006 | Key resource unavailability | Low | High | 8 | PM | Active | Feb 8 |
| R-007 | Performance issues under load | Medium | High | 12 | TL | Active | Feb 8 |

### 3.2 Risk Details

#### R-001: Payment Gateway Approval Delays

| Field | Details |
|-------|---------|
| **Risk ID** | R-001 |
| **Risk Statement** | Payment gateway (bKash/Nagad/SSLCommerz) approval may take longer than planned |
| **Category** | External |
| **Probability** | High (60%) |
| **Impact** | High (2-3 week delay) |
| **Risk Score** | 16 |
| **Owner** | Project Manager |
| **Status** | Active |

**Triggers:**
- No response from gateway provider within 1 week
- Documentation requests from provider
- Compliance review required

**Impact Analysis:**
- Schedule: 2-3 week delay to payment integration
- Sprint 4 may need replanning
- MVP may launch with limited payment options

**Mitigation Strategy:**
- Start applications immediately (Week 1)
- Apply to all three providers in parallel
- Build abstracted payment interface
- Develop Cash on Delivery as fallback

**Mitigation Actions:**
| Action | Owner | Due Date | Status |
|--------|-------|----------|--------|
| Submit bKash application | PM | Feb 5 | Complete |
| Submit Nagad application | PM | Feb 5 | Complete |
| Submit SSLCommerz application | PM | Feb 5 | Complete |
| Design payment abstraction layer | TL | Feb 20 | In Progress |
| Implement COD option | Backend | Mar 15 | Planned |

**Contingency Plan:**
If approval not received by Week 8:
1. Launch with SSLCommerz (cards) + COD only
2. Add bKash/Nagad in Sprint 5
3. Negotiate timeline extension with stakeholders

**Risk Trend:** Stable

---

#### R-002: ERP Integration Complexity

| Field | Details |
|-------|---------|
| **Risk ID** | R-002 |
| **Risk Statement** | Odoo ERP integration may be more complex than estimated |
| **Category** | Technical |
| **Probability** | High (60%) |
| **Impact** | High (significant dev effort) |
| **Risk Score** | 16 |
| **Owner** | Technical Lead |
| **Status** | Active |

**Triggers:**
- API limitations discovered
- Undocumented customizations
- Data model mismatches

**Impact Analysis:**
- Schedule: 1-2 week delay
- Budget: May require additional consultant
- Quality: Rushed integration may have bugs

**Mitigation Strategy:**
- Early proof of concept
- Engage Odoo specialist
- Document all customizations
- Build fallback batch sync

**Mitigation Actions:**
| Action | Owner | Due Date | Status |
|--------|-------|----------|--------|
| Conduct integration POC | TL | Feb 20 | Planned |
| Document Odoo customizations | IT | Feb 28 | Planned |
| Identify Odoo consultant | PM | Feb 15 | In Progress |
| Create data mapping doc | BA | Mar 5 | Planned |

**Contingency Plan:**
If integration proves complex:
1. Use batch sync instead of real-time
2. Extend Sprint 5 by 1 week
3. Bring in Odoo consultant

**Risk Trend:** Decreasing (POC will clarify)

---

#### R-003: Scope Creep

| Field | Details |
|-------|---------|
| **Risk ID** | R-003 |
| **Risk Statement** | Stakeholders may request additional features beyond agreed scope |
| **Category** | Project Management |
| **Probability** | High (70%) |
| **Impact** | Medium (budget/schedule pressure) |
| **Risk Score** | 12 |
| **Owner** | Project Manager |
| **Status** | Active |

**Triggers:**
- Demo feedback includes "nice to have" requests
- Business requirements evolve
- Competitive pressure

**Impact Analysis:**
- Schedule: Potential delays
- Budget: Overrun risk
- Quality: Rushed delivery

**Mitigation Strategy:**
- Strict change control process
- Clear scope documentation
- Phase 2 feature list
- Regular stakeholder education

**Mitigation Actions:**
| Action | Owner | Due Date | Status |
|--------|-------|----------|--------|
| Implement CR process | PM | Feb 10 | Complete |
| Create Phase 2 backlog | PO | Feb 20 | Planned |
| Present scope at kickoff | PM | Feb 9 | Complete |
| Weekly scope review | PM | Ongoing | Active |

**Contingency Plan:**
If scope creep occurs:
1. Formal CR process
2. Trade-off analysis
3. Phase 2 prioritization

**Risk Trend:** Stable

---

#### R-004: Mobile App Store Rejection

| Field | Details |
|-------|---------|
| **Risk ID** | R-004 |
| **Risk Statement** | Mobile apps may be rejected by Apple App Store or Google Play Store |
| **Category** | Technical |
| **Probability** | Medium (30%) |
| **Impact** | Medium (1-2 week delay) |
| **Risk Score** | 9 |
| **Owner** | Mobile Developer |
| **Status** | Active |

**Triggers:**
- Guideline violations
- Missing documentation
- Technical issues

**Mitigation Strategy:**
- Early review of store guidelines
- Pre-submission checklist
- Beta testing via TestFlight/Internal Testing
- Buffer time in schedule

**Mitigation Actions:**
| Action | Owner | Due Date | Status |
|--------|-------|----------|--------|
| Review Apple guidelines | Mobile | Mar 1 | Planned |
| Review Google guidelines | Mobile | Mar 1 | Planned |
| Create submission checklist | Mobile | Apr 1 | Planned |
| Schedule store review buffer | PM | May 15 | Planned |

**Contingency Plan:**
If rejected:
1. Address feedback immediately
2. Expedited review request
3. Launch with web app if critical

**Risk Trend:** Stable

---

#### R-005: Third-Party API Changes

| Field | Details |
|-------|---------|
| **Risk ID** | R-005 |
| **Risk Statement** | Third-party APIs (marketplaces, logistics) may change |
| **Category** | External |
| **Probability** | Medium (30%) |
| **Impact** | Medium (integration rework) |
| **Risk Score** | 9 |
| **Owner** | Technical Lead |
| **Status** | Monitoring |

**Triggers:**
- API version deprecation
- Breaking changes announced
- Service discontinuation

**Mitigation Strategy:**
- Abstraction layers in code
- API versioning support
- Monitoring API changelogs
- Alternative provider identification

**Risk Trend:** Stable

---

#### R-006: Key Resource Unavailability

| Field | Details |
|-------|---------|
| **Risk ID** | R-006 |
| **Risk Statement** | Key team member may become unavailable |
| **Category** | Resource |
| **Probability** | Low (20%) |
| **Impact** | High (significant delay) |
| **Risk Score** | 8 |
| **Owner** | Project Manager |
| **Status** | Active |

**Triggers:**
- Resignation
- Extended illness
- Family emergency
- Reassigned to other project

**Mitigation Strategy:**
- Cross-training
- Knowledge documentation
- Contractor network
- Competitive retention

**Mitigation Actions:**
| Action | Owner | Due Date | Status |
|--------|-------|----------|--------|
| Document architecture decisions | TL | Ongoing | Active |
| Cross-train backend developers | TL | Mar 15 | Planned |
| Identify contractor pool | PM | Feb 28 | Planned |
| Regular 1:1s with team | PM | Weekly | Active |

**Risk Trend:** Stable

---

#### R-007: Performance Issues Under Load

| Field | Details |
|-------|---------|
| **Risk ID** | R-007 |
| **Risk Statement** | Website may not perform under expected load |
| **Category** | Technical |
| **Probability** | Medium (40%) |
| **Impact** | High (poor user experience) |
| **Risk Score** | 12 |
| **Owner** | Technical Lead |
| **Status** | Active |

**Triggers:**
- Load testing failures
- Slow API responses
- Database bottlenecks

**Mitigation Strategy:**
- Performance testing early
- Scalable architecture
- Caching strategy
- Database optimization

**Mitigation Actions:**
| Action | Owner | Due Date | Status |
|--------|-------|----------|--------|
| Define performance benchmarks | TL | Mar 1 | Planned |
| Implement caching layer | Backend | Apr 1 | Planned |
| Database indexing strategy | Backend | Mar 15 | Planned |
| Load testing in Sprint 4 | QA | Apr 10 | Planned |

**Risk Trend:** Stable

---

### 3.3 Closed Risks

| ID | Risk Description | Closure Date | Reason |
|----|------------------|--------------|--------|
| R-000 | Sample risk | Feb 1 | Mitigated |

### 3.4 Risk Scoring Matrix

| Probability | Low Impact (2) | Medium Impact (3) | High Impact (4) |
|-------------|----------------|-------------------|-----------------|
| **High (4)** | 8 | 12 | **16** |
| **Medium (3)** | 6 | **9** | **12** |
| **Low (2)** | 4 | 6 | **8** |

**Score Interpretation:**
- 16: Critical - Immediate action required
- 12: High - Active management required
- 9: Medium - Monitor and mitigate
- 8: Low - Monitor
- < 8: Accept

---

## 4. Action Register

### 4.1 Open Actions

| ID | Action | Related To | Owner | Due Date | Status | Priority |
|----|--------|------------|-------|----------|--------|----------|
| A-001 | Follow up with bKash on API docs | I-001 | PM | Feb 16 | Open | High |
| A-002 | Visit bKash office if no response | I-001 | PM | Feb 17 | Open | High |
| A-003 | Source alternative laptop vendor | I-002 | IT | Feb 16 | Open | Medium |
| A-004 | Schedule product photo shoot | I-003 | Marketing | Feb 17 | Open | Medium |
| A-005 | Design payment abstraction layer | R-001 | TL | Feb 20 | In Progress | High |
| A-006 | Conduct ERP integration POC | R-002 | TL | Feb 20 | Open | High |
| A-007 | Create Phase 2 backlog | R-003 | PO | Feb 20 | Open | Medium |
| A-008 | Review app store guidelines | R-004 | Mobile | Mar 1 | Open | Low |
| A-009 | Document architecture decisions | R-006 | TL | Ongoing | In Progress | Medium |
| A-010 | Define performance benchmarks | R-007 | TL | Mar 1 | Open | Medium |

### 4.2 Action Status Definitions

| Status | Definition |
|--------|------------|
| **Open** | Not yet started |
| **In Progress** | Actively being worked |
| **Blocked** | Cannot proceed (reason noted) |
| **Complete** | Finished |
| **Cancelled** | No longer needed |

---

## 5. Reporting and Review

### 5.1 Regular Reviews

| Review | Frequency | Participants | Focus |
|--------|-----------|--------------|-------|
| Daily Standup | Daily | Dev Team | New issues, blockers |
| Risk Review | Weekly | PM, TL, PO | Risk status, actions |
| Issue Review | Weekly | PM, Team Leads | Issue resolution |
| CCB Meeting | Weekly | CCB Members | High-impact items |

### 5.2 Metrics

| Metric | Target | Current |
|--------|--------|---------|
| Open Critical Issues | 0 | 0 |
| Open High Issues | ≤ 2 | 1 |
| Avg Issue Resolution Time | < 5 days | TBD |
| Open Critical/High Risks | ≤ 3 | 3 |
| Risk Mitigation Progress | > 70% | TBD |
| Overdue Actions | 0 | 0 |

---

## Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | Feb 8, 2026 | PM | Initial risks identified |
| 1.0 | Feb 8, 2026 | PM | Active baseline |

---

*Document End - This log is updated continuously throughout the project*
