# Change Control Process

## Smart Distribution D2C E-Commerce Project

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | PM-010-CCP |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Project Manager |
| **Status** | Approved |

---

## 1. Change Control Overview

### 1.1 Purpose
This document defines the Change Control Process for managing changes to project scope, schedule, budget, and quality throughout the Smart Distribution D2C E-Commerce Project lifecycle.

### 1.2 Change Control Objectives

| Objective | Description |
|-----------|-------------|
| **Control** | Prevent unauthorized changes |
| **Visibility** | Ensure all changes are visible |
| **Impact Analysis** | Understand full impact before approval |
| **Traceability** | Track changes from request to implementation |
| **Communication** | Inform all stakeholders of changes |

### 1.3 Types of Changes

| Type | Description | Examples |
|------|-------------|----------|
| **Scope Change** | Add/remove/modify requirements | New feature, removed functionality |
| **Schedule Change** | Modify timeline | Extended deadline, compressed schedule |
| **Budget Change** | Modify costs | Additional funding, cost reduction |
| **Quality Change** | Modify quality standards | Acceptance criteria change |
| **Resource Change** | Modify team/resources | New team member, contractor |
| **Process Change** | Modify methodology | New tool, changed workflow |

---

## 2. Change Control Board (CCB)

### 2.1 CCB Composition

| Role | Name | Responsibility |
|------|------|----------------|
| **Chair** | Project Sponsor | Final approval, budget authority |
| **Member** | Project Manager | Process facilitation, impact assessment |
| **Member** | Product Owner | Business impact, priority assessment |
| **Member** | Technical Lead | Technical impact, feasibility |
| **Member** | Finance Representative | Budget impact, funding |

### 2.2 CCB Authority Levels

| Change Impact | Authority | Response Time |
|---------------|-----------|---------------|
| < BDT 50,000, < 1 week | Project Manager | 24 hours |
| BDT 50,000-100,000, 1-2 weeks | Change Control Board | 3 days |
| > BDT 100,000, > 2 weeks | Project Sponsor | 5 days |
| Strategic/Business Impact | Steering Committee | 1 week |

### 2.3 CCB Meeting Schedule

| Meeting Type | Frequency | Purpose |
|--------------|-----------|---------|
| **Regular CCB** | Weekly | Review pending changes |
| **Emergency CCB** | As needed | Urgent change decisions |
| **Steering Committee** | Monthly | Strategic changes |

---

## 3. Change Request Process

### 3.1 Process Flow

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         CHANGE REQUEST PROCESS                              │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Submit    │────▶│   Log &     │────▶│   Initial   │────▶│   Impact    │
│     CR      │     │  Assign ID  │     │   Review    │     │  Analysis   │
└─────────────┘     └─────────────┘     └─────────────┘     └──────┬──────┘
                                                                   │
                          ┌────────────────────────────────────────┘
                          │
                          ▼
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  Implement  │◀────│    CCB      │◀────│   Present   │◀────│   Document  │
│  (if approved)│    │  Decision   │     │   to CCB    │     │   Impact    │
└──────┬──────┘     └─────────────┘     └─────────────┘     └─────────────┘
       │
       ▼
┌─────────────┐     ┌─────────────┐
│   Verify    │────▶│   Close CR  │
│   & Close   │     │   Record    │
└─────────────┘     └─────────────┘
```

### 3.2 Process Steps

#### Step 1: Submit Change Request

**Who Can Submit:**
- Any project stakeholder
- Team members
- External vendors
- Client representatives

**Submission Method:**
- Change Request Form (Appendix A)
- Email to Project Manager
- Jira/Project Management Tool

**Required Information:**
- Change description
- Justification
- Requestor details
- Date submitted

#### Step 2: Log and Assign ID

| Field | Description |
|-------|-------------|
| **CR ID Format** | CR-[YYYY]-[NNN] (e.g., CR-2026-001) |
| **Logging** | Enter in Change Log |
| **Acknowledgment** | Send receipt to requestor within 24 hours |
| **Initial Triage** | PM reviews for completeness |

#### Step 3: Initial Review

**Activities:**
- Verify CR completeness
- Check for duplicates
- Assess urgency
- Assign priority
- Determine if CR is valid

**Outcomes:**
- Accept for analysis
- Request more information
- Reject with explanation

#### Step 4: Impact Analysis

**Analysis Dimensions:**

| Dimension | Analyst | Output |
|-----------|---------|--------|
| Scope Impact | BA | Requirements change |
| Schedule Impact | PM | Schedule adjustment |
| Cost Impact | PM/Finance | Cost estimate |
| Technical Impact | Tech Lead | Technical assessment |
| Quality Impact | QA | Quality implications |
| Risk Impact | PM | Risk assessment |

**Impact Analysis Template:**

```
CHANGE IMPACT ANALYSIS

CR ID: [ID]
Title: [Title]

SCOPE IMPACT:
- New/Modified/Removed requirements:
- WBS changes:
- Deliverable changes:

SCHEDULE IMPACT:
- Current completion date:
- Revised completion date:
- Schedule variance:

COST IMPACT:
- Estimated cost:
- Budget impact:
- Funding source:

TECHNICAL IMPACT:
- Architecture changes:
- Integration impact:
- Technical risk:

QUALITY IMPACT:
- Testing impact:
- Quality risk:

RECOMMENDATION: [Approve/Reject/Defer]
```

#### Step 5: CCB Review

**Pre-Meeting:**
- Distribute CR and analysis 24 hours before
- Prepare presentation
- Gather questions

**Meeting Agenda:**
1. Review CR summary (5 min)
2. Impact presentation (10 min)
3. Discussion (10 min)
4. Decision (5 min)

**Decision Options:**
| Decision | Meaning | Next Step |
|----------|---------|-----------|
| **Approve** | Proceed with change | Update baseline, implement |
| **Approve with Conditions** | Proceed with modifications | Revise CR, then implement |
| **Defer** | Decision postponed | Schedule for future review |
| **Reject** | Do not proceed | Close CR, document reason |
| **Need More Info** | Insufficient information | Request additional analysis |

#### Step 6: Implementation

**Approved Changes:**
- Update project baseline
- Assign implementation resources
- Track in project schedule
- Update RTM
- Communicate to team

#### Step 7: Verification and Closure

**Verification:**
- Confirm change implemented correctly
- Test where applicable
- Verify documentation updated
- Obtain sign-off

**Closure:**
- Update CR status to "Closed"
- Document actual impact
- Archive CR record
- Update lessons learned

---

## 4. Change Request Form

### 4.1 Form Template

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CHANGE REQUEST FORM                                      │
│                    Smart Distribution E-Commerce Project                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  CR ID:                    Date Submitted:                                  │
│  Status:                   Priority:                                        │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│  1. CHANGE REQUESTOR                                                        │
│                                                                             │
│     Name:                                                                   │
│     Role/Department:                                                        │
│     Contact:                                                                │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│  2. CHANGE DESCRIPTION                                                      │
│                                                                             │
│     Title:                                                                  │
│                                                                             │
│     Description of Change:                                                  │
│                                                                             │
│                                                                             │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│  3. CHANGE JUSTIFICATION                                                    │
│                                                                             │
│     Business Need:                                                          │
│                                                                             │
│     Why is this change needed?                                              │
│                                                                             │
│     Consequences of Not Implementing:                                       │
│                                                                             │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│  4. CHANGE TYPE                                                             │
│                                                                             │
│     [ ] Scope Addition    [ ] Scope Removal    [ ] Scope Modification       │
│     [ ] Schedule Change   [ ] Budget Change    [ ] Quality Change           │
│     [ ] Resource Change   [ ] Process Change   [ ] Other: _________         │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│  5. URGENCY                                                                 │
│                                                                             │
│     [ ] Critical - Immediate action required                                │
│     [ ] High - Within 1 week                                                │
│     [ ] Medium - Within 2 weeks                                             │
│     [ ] Low - Next release/phase                                            │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│  6. REQUESTED BY DATE                                                       │
│                                                                             │
│     Desired Implementation Date:                                            │
│                                                                             │
│     Is this date flexible? [ ] Yes  [ ] No                                  │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│  7. SUPPORTING DOCUMENTS                                                    │
│                                                                             │
│     [ ] Requirements Document     [ ] Design Mockups                        │
│     [ ] Technical Specification   [ ] Business Case                         │
│     [ ] Vendor Quote              [ ] Other: _________                      │
│                                                                             │
│     Attachments: ________________________________________________           │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│  8. SIGNATURES                                                              │
│                                                                             │
│     Requestor Signature: _______________________ Date: _________            │
│                                                                             │
│     PM Receipt: _______________________________ Date: _________             │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 4.2 Electronic Submission

For electronic submission, email the completed form to:
- **Email:** sd-ecommerce-changes@smartdistribution.com
- **Subject:** [CR] [Brief Title] - [Requestor Name]

Or submit via Jira using the "Change Request" issue type.

---

## 5. Change Log

### 5.1 Change Log Template

| CR ID | Title | Type | Priority | Submitted | Status | Decision | Impact | Closed |
|-------|-------|------|----------|-----------|--------|----------|--------|--------|
| | | | | | | | | |

### 5.2 Status Definitions

| Status | Definition |
|--------|------------|
| **Submitted** | CR received, awaiting review |
| **Under Review** | Being analyzed for impact |
| **Pending Decision** | Awaiting CCB decision |
| **Approved** | Approved for implementation |
| **Rejected** | Not approved |
| **Deferred** | Postponed to future |
| **In Progress** | Being implemented |
| **Implemented** | Change complete, verifying |
| **Closed** | Complete and verified |
| **Cancelled** | Withdrawn by requestor |

---

## 6. Scope Control

### 6.1 Scope Change Thresholds

| Threshold | Action Required |
|-----------|-----------------|
| < 5% of baseline scope | PM approval with notification |
| 5-15% of baseline scope | CCB approval required |
| > 15% of baseline scope | Sponsor approval required |

### 6.2 Gold Plating Prevention

| Prevention Measure | Implementation |
|-------------------|----------------|
| Clear requirements | Signed-off PRD |
| Change control enforcement | No changes without CR |
| Team education | Training on scope control |
| Regular reviews | Sprint planning discipline |
| Escalation | Report unauthorized changes |

### 6.3 Scope Creep Indicators

| Indicator | Response |
|-----------|----------|
| Unplanned tasks increasing | Review and document |
| Estimates consistently low | Re-estimate, assess scope |
| Team working extra hours | Analyze scope vs capacity |
| Features not in requirements | Reject or submit CR |
| Stakeholder "small requests" | Channel through CR process |

---

## 7. Schedule Control

### 7.1 Schedule Change Process

1. **Identify Schedule Impact**
   - Analyze task dependencies
   - Assess critical path impact
   - Evaluate resource availability

2. **Develop Recovery Options**
   - Crashing (add resources)
   - Fast-tracking (parallel tasks)
   - Scope reduction
   - Schedule extension

3. **Present to CCB**
   - Impact analysis
   - Options with pros/cons
   - Recommendation

4. **Update Baseline**
   - If approved, update schedule
   - Communicate new dates
   - Track variance

### 7.2 Schedule Change Thresholds

| Variance | Action |
|----------|--------|
| < 3 days | Team manages, PM monitors |
| 3-7 days | PM action required |
| > 7 days | CCB notification required |
| > 2 weeks | Sponsor escalation |

---

## 8. Budget Control

### 8.1 Budget Change Process

1. **Estimate Change Cost**
   - Direct costs (labor, materials)
   - Indirect costs (overhead)
   - Contingency (if needed)

2. **Identify Funding Source**
   - Contingency reserve
   - Management reserve
   - Additional budget request
   - Scope trade-off

3. **CCB Review**
   - Cost-benefit analysis
   - ROI assessment
   - Risk evaluation

4. **Implementation**
   - Update budget baseline
   - Adjust forecasts
   - Track actuals

### 8.2 Budget Change Thresholds

| Amount | Authority |
|--------|-----------|
| < BDT 10,000 | PM approval |
| BDT 10,000 - 50,000 | CCB approval |
| > BDT 50,000 | Sponsor approval |

---

## 9. Configuration Management

### 9.1 Baseline Management

| Baseline | Components | Change Authority |
|----------|------------|------------------|
| **Scope Baseline** | WBS, Requirements, Scope Statement | CCB |
| **Schedule Baseline** | Gantt Chart, Milestones | CCB |
| **Cost Baseline** | Budget, Resource Plan | CCB |
| **Quality Baseline** | Standards, Metrics | CCB |

### 9.2 Version Control

| Artifact | Version Format | Storage |
|----------|---------------|---------|
| Requirements | vX.Y | Document Repository |
| Design Documents | vX.Y | Document Repository |
| Project Plan | vX.Y | Project Management Tool |
| Code | Git commit hash | Git Repository |

### 9.3 Baseline Updates

When CR is approved:
1. Update affected baseline document
2. Increment version number
3. Update RTM
4. Distribute to stakeholders
5. Archive previous version

---

## 10. Communication of Changes

### 10.1 Communication Requirements

| Stakeholder | Communication | Timing |
|-------------|---------------|--------|
| Team Members | Daily standup, Slack | Immediate |
| Project Manager | Status report | Weekly |
| CCB Members | CR summary | Before meeting |
| Sponsor | Significant changes | Within 24 hours |
| All Stakeholders | Change bulletin | Weekly digest |

### 10.2 Change Communication Template

```
CHANGE NOTIFICATION

CR ID: [ID]
Title: [Title]
Status: [Approved/Rejected/Implemented]

Description:
[Brief description]

Impact:
- Scope: [Impact]
- Schedule: [Impact]
- Budget: [Impact]

Implementation:
[When and how]

Contact:
[For questions]
```

---

## 11. Metrics and Reporting

### 11.1 Change Metrics

| Metric | Formula | Target |
|--------|---------|--------|
| Change Request Rate | CRs per week | < 3 |
| Approval Rate | Approved / Total | 60-70% |
| Average Resolution Time | Days from submit to decision | < 5 days |
| Scope Creep % | (Changed scope / Original scope) x 100 | < 10% |
| Rework % | (Rework hours / Total hours) x 100 | < 15% |

### 11.2 Change Report

**Weekly Change Report:**
- New CRs this week
- CRs resolved this week
- Open CRs by status
- Approved changes summary
- Budget impact summary

---

## Appendices

### Appendix A: Change Request Form (Blank)

[See Section 4.1 for template]

### Appendix B: Impact Analysis Template

[See Section 3.4 for template]

### Appendix C: CCB Meeting Minutes Template

```
CHANGE CONTROL BOARD MEETING MINUTES

Date: [Date]
Attendees: [Names]

CHANGES REVIEWED:

1. CR-XXXX: [Title]
   - Presenter: [Name]
   - Discussion: [Summary]
   - Decision: [Approved/Rejected/Deferred]
   - Action Items: [List]

...

NEXT MEETING: [Date]

Minutes Prepared By: [Name]
Date: [Date]
```

### Appendix D: Emergency Change Procedure

For urgent changes requiring immediate action:

1. **Requestor** contacts PM by phone/email
2. **PM** assesses urgency and impact
3. If truly urgent, **PM** convenes emergency CCB call
4. **Decision** made on call
5. **Documentation** completed within 24 hours
6. **Retrospective** review in next regular CCB

---

## Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | Feb 4, 2026 | PM | Initial process draft |
| 0.2 | Feb 6, 2026 | PM | CCB composition added |
| 1.0 | Feb 8, 2026 | PM | Approved baseline |

---

*Document End*
