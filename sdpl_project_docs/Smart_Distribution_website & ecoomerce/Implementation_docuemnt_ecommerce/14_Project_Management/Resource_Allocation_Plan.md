# Resource Allocation Plan

## Smart Distribution D2C E-Commerce Project

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | PM-005-RAP |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Project Manager |
| **Status** | Approved |

---

## 1. Resource Planning Overview

### 1.1 Purpose
This Resource Allocation Plan defines the human, technical, and material resources required for the successful completion of the Smart Distribution D2C E-Commerce Project.

### 1.2 Resource Categories

| Category | Description |
|----------|-------------|
| **Human Resources** | Project team members and stakeholders |
| **Technical Resources** | Hardware, software, and infrastructure |
| **Financial Resources** | Budget allocation by category |
| **External Resources** | Vendors, consultants, and third-party services |

---

## 2. Human Resources

### 2.1 Project Team Structure

```
┌─────────────────────────────────────────────────────────────┐
│                    PROJECT SPONSOR                          │
│                      (CEO/MD)                               │
│                  5% allocation                              │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│                   PROJECT MANAGER                           │
│                    (100% FTE)                               │
└──────────────────────┬──────────────────────────────────────┘
                       │
       ┌───────────────┼───────────────┬───────────────┐
       │               │               │               │
┌──────▼──────┐ ┌──────▼──────┐ ┌──────▼──────┐ ┌──────▼──────┐
│   PRODUCT   │ │  TECHNICAL  │ │    DESIGN   │ │    QA       │
│   OWNER     │ │   LEAD      │ │    TEAM     │ │   LEAD      │
│  (25% FTE)  │ │  (100% FTE) │ │  (100% FTE) │ │  (100% FTE) │
└──────┬──────┘ └──────┬──────┘ └──────┬──────┘ └──────┬──────┘
       │               │               │               │
       │    ┌──────────┴──────────┐    │               │
       │    │                     │    │               │
┌──────▼────▼──────┐    ┌─────────▼────▼──────┐       │
│  DEVELOPMENT      │    │   DEVOPS/INFRA      │       │
│    TEAM           │    │                     │       │
│  (3 Developers)   │    │  (1 Engineer)       │       │
└───────────────────┘    └─────────────────────┘       │
```

### 2.2 Team Member Profiles

#### Core Project Team

| Role | Name | Allocation | Start Date | End Date | Rate/Day | Total Cost |
|------|------|------------|------------|----------|----------|------------|
| Project Manager | TBD | 100% | Feb 9 | Jun 19 | BDT 15,000 | BDT 1,350,000 |
| Product Owner | Marketing Head | 25% | Feb 9 | Jun 19 | BDT 20,000 | BDT 450,000 |
| Technical Lead | TBD | 100% | Feb 9 | Jun 19 | BDT 18,000 | BDT 1,620,000 |
| Backend Developer | TBD | 100% | Feb 9 | Jun 19 | BDT 12,000 | BDT 1,080,000 |
| Frontend Developer | TBD | 100% | Feb 9 | Jun 19 | BDT 12,000 | BDT 1,080,000 |
| Mobile Developer | TBD | 100% | Mar 9 | Jun 19 | BDT 14,000 | BDT 840,000 |
| QA Engineer | TBD | 100% | Mar 9 | Jun 19 | BDT 10,000 | BDT 600,000 |
| DevOps Engineer | TBD | 50% | Feb 9 | Jun 19 | BDT 15,000 | BDT 300,000 |
| UI/UX Designer | TBD | 75% | Feb 9 | Apr 10 | BDT 10,000 | BDT 375,000 |
| Business Analyst | TBD | 50% | Feb 9 | Mar 20 | BDT 12,000 | BDT 180,000 |
| **Total Core Team** | | | | | | **BDT 7,875,000** |

*Note: Internal resources costs are absorbed; external contractor costs need allocation*

### 2.3 Resource Allocation Matrix (RACI)

| Task/Activity | PM | PO | TL | Backend | Frontend | Mobile | QA | DevOps | Designer | BA |
|---------------|----|----|----|---------|----------|--------|----|--------|----------|----|
| **INITIATION** |
| Project Charter | A | C | I | I | I | I | I | I | I | R |
| Requirements Gathering | C | A | C | I | I | I | I | I | I | R |
| **PLANNING** |
| Architecture Design | C | I | A/R | C | C | C | I | C | I | I |
| UI/UX Design | C | A | C | I | C | C | I | I | R | I |
| Sprint Planning | A | R | C | C | C | C | C | I | I | I |
| **EXECUTION** |
| Backend Development | I | C | A | R | I | I | I | I | I | I |
| Frontend Development | I | C | A | C | R | I | I | I | C | I |
| Mobile Development | I | C | A | C | I | R | I | I | C | I |
| Database Design | I | I | A | R | I | I | I | I | I | I |
| API Development | I | I | A | R | C | C | I | I | I | I |
| Testing | C | C | C | C | C | C | A | I | I | I |
| Deployment | C | I | C | C | C | C | C | R/A | I | I |
| **MONITORING** |
| Status Reporting | R/A | C | I | I | I | I | C | I | I | I |
| Quality Assurance | C | C | C | C | C | C | R/A | I | I | I |
| **CLOSURE** |
| Training | R/A | C | C | I | I | I | I | I | I | I |
| Documentation | C | I | R | C | C | C | I | I | I | I |
| Handover | R/A | C | C | C | C | C | I | C | I | I |

**Legend:** R = Responsible, A = Accountable, C = Consulted, I = Informed

### 2.4 Resource Loading by Phase

#### Phase 1: Foundation (Weeks 1-4)

| Resource | Week 1 | Week 2 | Week 3 | Week 4 | Total Hours |
|----------|--------|--------|--------|--------|-------------|
| Project Manager | 40 | 40 | 40 | 40 | 160 |
| Product Owner | 10 | 10 | 10 | 10 | 40 |
| Technical Lead | 16 | 40 | 40 | 40 | 136 |
| Backend Developer | 16 | 40 | 40 | 40 | 136 |
| Frontend Developer | 16 | 40 | 40 | 40 | 136 |
| DevOps Engineer | 24 | 40 | 24 | 40 | 128 |
| UI/UX Designer | 24 | 40 | 40 | 40 | 144 |
| Business Analyst | 20 | 20 | 20 | 0 | 60 |

#### Phase 2: Core Development (Weeks 5-10)

| Resource | Week 5-6 | Week 7-8 | Week 9-10 | Total Hours |
|----------|----------|----------|-----------|-------------|
| Project Manager | 24 | 24 | 40 | 176 |
| Product Owner | 10 | 10 | 10 | 60 |
| Technical Lead | 24 | 24 | 40 | 176 |
| Backend Developer | 40 | 40 | 40 | 240 |
| Frontend Developer | 40 | 40 | 40 | 240 |
| Mobile Developer | 16 | 16 | 16 | 96 |
| QA Engineer | 24 | 24 | 40 | 176 |
| DevOps Engineer | 16 | 16 | 16 | 96 |

#### Phase 3: Integration (Weeks 11-14)

| Resource | Week 11-12 | Week 13-14 | Total Hours |
|----------|------------|------------|-------------|
| Project Manager | 24 | 24 | 192 |
| Product Owner | 10 | 10 | 80 |
| Technical Lead | 40 | 24 | 256 |
| Backend Developer | 40 | 40 | 320 |
| Frontend Developer | 40 | 24 | 256 |
| Mobile Developer | 40 | 40 | 320 |
| QA Engineer | 40 | 40 | 320 |
| DevOps Engineer | 16 | 16 | 128 |

#### Phase 4: Mobile (Weeks 15-16)

| Resource | Week 15 | Week 16 | Total Hours |
|----------|---------|---------|-------------|
| Project Manager | 24 | 24 | 96 |
| Technical Lead | 16 | 16 | 64 |
| Backend Developer | 16 | 16 | 64 |
| Frontend Developer | 16 | 16 | 64 |
| Mobile Developer | 40 | 40 | 160 |
| QA Engineer | 24 | 24 | 96 |
| DevOps Engineer | 8 | 8 | 32 |

#### Phase 5: Launch (Weeks 17-18)

| Resource | Week 17 | Week 18 | Total Hours |
|----------|---------|---------|-------------|
| Project Manager | 40 | 40 | 160 |
| Technical Lead | 24 | 24 | 96 |
| Backend Developer | 24 | 24 | 96 |
| Frontend Developer | 16 | 16 | 64 |
| Mobile Developer | 16 | 8 | 48 |
| QA Engineer | 40 | 24 | 128 |
| DevOps Engineer | 24 | 24 | 96 |

#### Phase 6: Closure (Weeks 19-20)

| Resource | Week 19 | Week 20 | Total Hours |
|----------|---------|---------|-------------|
| Project Manager | 40 | 40 | 160 |
| Technical Lead | 16 | 16 | 64 |
| Backend Developer | 16 | 16 | 64 |
| Frontend Developer | 8 | 8 | 32 |
| QA Engineer | 16 | 16 | 64 |
| DevOps Engineer | 8 | 8 | 32 |

---

## 3. Resource Availability Calendar

### 3.1 Working Schedule

| Parameter | Value |
|-----------|-------|
| Working Days | Sunday - Thursday |
| Working Hours | 9:00 AM - 6:00 PM |
| Lunch Break | 1:00 PM - 2:00 PM |
| Daily Standup | 9:30 AM - 9:45 AM |
| Sprint Planning | Monday, 9:00 AM - 11:00 AM (Bi-weekly) |
| Sprint Review | Friday, 10:00 AM - 11:00 AM (Bi-weekly) |
| Retrospective | Friday, 2:00 PM - 3:00 PM (Bi-weekly) |

### 3.2 Holidays and Non-Working Days

| Date | Holiday | Impact |
|------|---------|--------|
| Feb 21, 2026 | International Mother Language Day | 1 day |
| Mar 17, 2026 | Sheikh Mujib's Birthday | 1 day |
| Mar 26, 2026 | Independence Day | 1 day |
| Apr 14, 2026 | Pahela Baishakh | 1 day |
| May 1, 2026 | May Day | 1 day |
| Variable | Eid-ul-Fitr* | 3-5 days |

*Exact dates to be confirmed based on moon sighting

### 3.3 Resource Vacation Planning

| Resource | Planned Leave | Backup |
|----------|---------------|--------|
| Project Manager | None planned | Technical Lead |
| Technical Lead | None planned | Backend Developer |
| Backend Developer | 2 days (Mar) | Technical Lead |
| Frontend Developer | 2 days (Apr) | Technical Lead |
| Mobile Developer | None planned | Technical Lead |
| QA Engineer | None planned | Project Manager |

---

## 4. Technical Resources

### 4.1 Development Hardware

| Resource | Specification | Quantity | Owner | Cost (BDT) |
|----------|---------------|----------|-------|------------|
| Development Laptops | i7, 32GB RAM, 1TB SSD | 6 | Company | 720,000 |
| Test Devices - iOS | iPhone 14, iPad | 2 | Company | 200,000 |
| Test Devices - Android | Samsung, Xiaomi | 3 | Company | 120,000 |
| External Monitors | 27" 4K | 6 | Company | 180,000 |
| Ergonomic Accessories | Keyboard, mouse, stand | 6 | Company | 60,000 |
| **Total Hardware** | | | | **1,280,000** |

### 4.2 Software Licenses

| Software | License Type | Quantity | Cost (BDT) | Period |
|----------|--------------|----------|------------|--------|
| JetBrains IDE | Commercial | 6 | 180,000 | Annual |
| Figma | Professional | 2 | 60,000 | Annual |
| Adobe Creative Suite | Team | 2 | 120,000 | Annual |
| Postman | Team | 6 | 60,000 | Annual |
| BrowserStack | Live + Automate | 1 | 120,000 | Annual |
| GitHub | Team | 1 | 60,000 | Annual |
| **Total Software** | | | **600,000** | |

### 4.3 Infrastructure Resources

| Resource | Provider | Specification | Monthly Cost | Total (5 months) |
|----------|----------|---------------|--------------|------------------|
| Production Servers | DigitalOcean | 4 vCPU, 8GB RAM x 2 | BDT 15,000 | BDT 75,000 |
| Database Server | DigitalOcean | 4 vCPU, 16GB RAM | BDT 18,000 | BDT 90,000 |
| Load Balancer | DigitalOcean | - | BDT 3,000 | BDT 15,000 |
| CDN | Cloudflare | Pro Plan | BDT 4,000 | BDT 20,000 |
| Object Storage | DigitalOcean | 500GB | BDT 2,000 | BDT 10,000 |
| Backup Storage | DigitalOcean | 1TB | BDT 2,000 | BDT 10,000 |
| Monitoring | DataDog/New Relic | APM + Infra | BDT 8,000 | BDT 40,000 |
| SSL Certificates | Let's Encrypt/Cloudflare | Wildcard | Free | Free |
| **Total Infrastructure** | | | **BDT 52,000** | **BDT 260,000** |

---

## 5. Third-Party Services

### 5.1 API and Integration Costs

| Service | Provider | Setup Cost | Monthly Cost | Total (5 months) |
|---------|----------|------------|--------------|------------------|
| Payment Gateway - bKash | bKash | BDT 10,000 | Transaction % | BDT 10,000 |
| Payment Gateway - Nagad | Nagad | BDT 10,000 | Transaction % | BDT 10,000 |
| Payment Gateway - SSLCommerz | SSLCommerz | BDT 15,000 | Transaction % | BDT 15,000 |
| SMS Gateway | Twilio/Local | BDT 5,000 | BDT 3,000 | BDT 20,000 |
| Email Service | SendGrid/AWS SES | Free tier | BDT 2,000 | BDT 10,000 |
| Push Notifications | Firebase/OneSignal | Free | Free | Free |
| **Total API Services** | | **BDT 40,000** | **BDT 5,000** | **BDT 65,000** |

### 5.2 External Professional Services

| Service | Provider | Duration | Cost (BDT) |
|---------|----------|----------|------------|
| Security Audit | External Firm | 1 week | 100,000 |
| Performance Testing | External Firm | 1 week | 50,000 |
| SEO Consultation | SEO Expert | 2 weeks | 40,000 |
| Legal Review | Law Firm | Ad-hoc | 30,000 |
| **Total External Services** | | | **220,000** |

---

## 6. Budget Summary

### 6.1 Budget Allocation by Category

| Category | Amount (BDT) | Percentage |
|----------|-------------|------------|
| **Human Resources** | | |
| Internal Team (Loaded Cost) | 1,200,000 | 60% |
| External Contractors | 300,000 | 15% |
| **Technical Resources** | | |
| Hardware | 128,000 | 6.4% |
| Software Licenses | 100,000 | 5% |
| Infrastructure (5 months) | 260,000 | 13% |
| **Third-Party Services** | | |
| API Services | 65,000 | 3.3% |
| External Professional | 220,000 | 11% |
| **Contingency Reserve** | 100,000 | 5% |
| **Total Budget** | **2,373,000** | **100%** |

*Budget Range: BDT 1.5M - 2.5M. Target: BDT 2.0M*

### 6.2 Budget by Phase

| Phase | Budget (BDT) | Major Components |
|-------|-------------|------------------|
| Phase 1: Foundation | 350,000 | Planning, Design, Setup |
| Phase 2: Core Development | 600,000 | Development (Web) |
| Phase 3: Integration | 500,000 | Integrations, Testing |
| Phase 4: Mobile | 350,000 | Mobile Development |
| Phase 5: Launch | 150,000 | UAT, Deployment |
| Phase 6: Closure | 50,000 | Training, Documentation |

---

## 7. Resource Constraints and Assumptions

### 7.1 Constraints

| Constraint | Impact | Mitigation |
|------------|--------|------------|
| 3-person development team | Limited parallel development | Agile methodology, prioritization |
| Part-time Product Owner | Decision delays | Clear delegation, async decisions |
| Limited QA resources | Testing coverage risk | Automation, beta testing |
| Budget ceiling BDT 2.5M | Feature prioritization | Phased delivery |
| 20-week timeline | Resource intensity | Parallel workstreams |

### 7.2 Assumptions

| ID | Assumption | Risk if Invalid |
|----|------------|-----------------|
| A1 | Team members available as planned | Schedule delay |
| A2 | Hardware procurement within 1 week | Phase 1 delay |
| A3 | Third-party services available | Integration delay |
| A4 | No major scope changes | Budget overrun |
| A5 | Infrastructure setup smooth | Phase 1 delay |

---

## 8. Resource Management Process

### 8.1 Resource Acquisition

| Step | Activity | Owner | Timeline |
|------|----------|-------|----------|
| 1 | Identify resource needs | PM | Week -1 |
| 2 | Internal resource request | PM | Week -1 |
| 3 | External recruitment (if needed) | HR | Week -2 to 0 |
| 4 | Hardware procurement | IT | Week 0-1 |
| 5 | Software license procurement | IT | Week 0-1 |
| 6 | Resource onboarding | PM | Week 1 |

### 8.2 Resource Optimization

| Strategy | Description | Implementation |
|----------|-------------|----------------|
| Cross-training | Train developers on multiple areas | Weekly knowledge sharing |
| Flexible allocation | Adjust allocation based on need | Weekly resource review |
| Automation | Automate repetitive tasks | CI/CD, test automation |
| Outsourcing | Outsource non-core activities | Security audit, performance testing |

### 8.3 Resource Monitoring

| Metric | Frequency | Owner | Tool |
|--------|-----------|-------|------|
| Utilization Rate | Weekly | PM | Spreadsheet |
| Actual vs Planned | Weekly | PM | Jira/Dashboard |
| Budget Burn Rate | Weekly | PM | Financial System |
| Overtime Tracking | Weekly | PM | Timesheet |

---

## 9. Resource Risk Management

### 9.1 Resource Risks

| Risk | Probability | Impact | Mitigation Strategy |
|------|-------------|--------|---------------------|
| Key resource leaves | Low | High | Knowledge documentation, backup training |
| Skill gap identified | Medium | Medium | Training, external consultant |
| Resource conflict | Medium | Medium | Resource leveling, prioritization |
| Budget overrun | Low | High | Weekly budget tracking, change control |
| Hardware delay | Low | Medium | Early procurement, rental options |

### 9.2 Contingency Plans

| Scenario | Contingency Action | Cost |
|----------|-------------------|------|
| Developer unavailable | Hire contractor | BDT 2,000/day |
| Extended testing needed | Overtime, weekend work | BDT 5,000/day |
| Additional QA needed | External QA contractor | BDT 8,000/day |
| Infrastructure issues | Upgrade plan | BDT 50,000 |

---

## 10. Appendices

### Appendix A: Resource Request Form

```
RESOURCE REQUEST FORM

Request ID: _______________
Date: _______________
Requested By: _______________

Resource Details:
- Role/Skill Required: _______________
- Quantity: _______________
- Duration: _______________
- Start Date: _______________
- Justification: _______________

Approval:
- Project Manager: _______________
- Finance: _______________
- HR: _______________
```

### Appendix B: Resource Release Form

```
RESOURCE RELEASE FORM

Release ID: _______________
Date: _______________
Resource Name: _______________
Role: _______________

Release Details:
- Release Date: _______________
- Reason: _______________
- Knowledge Transfer: _______________
- Documentation Complete: Yes / No

Sign-off:
- Project Manager: _______________
- Resource: _______________
```

---

## Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | Feb 5, 2026 | PM | Initial draft |
| 0.2 | Feb 7, 2026 | PM | Budget details added |
| 1.0 | Feb 8, 2026 | PM | Approved baseline |

---

*Document End*
