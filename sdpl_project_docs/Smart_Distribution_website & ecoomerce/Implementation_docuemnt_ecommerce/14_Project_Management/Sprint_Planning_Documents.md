# Sprint Planning Documents

## Smart Distribution D2C E-Commerce Project

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | PM-011-SPD |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Scrum Master |
| **Status** | Active |

---

## 1. Sprint Planning Overview

### 1.1 Purpose
This document defines the sprint planning process, templates, and guidelines for the Smart Distribution D2C E-Commerce Project using Agile/Scrum methodology.

### 1.2 Sprint Parameters

| Parameter | Value |
|-----------|-------|
| **Sprint Duration** | 2 weeks (10 working days) |
| **Sprint Start** | Monday, 9:00 AM |
| **Sprint End** | Friday (Week 2), 5:00 PM |
| **Total Sprints** | 8 sprints |
| **Sprint Planning** | 4 hours (Monday Week 1) |
| **Daily Standup** | 15 minutes, 9:30 AM |
| **Sprint Review** | 2 hours (Friday Week 2, 10 AM) |
| **Retrospective** | 1 hour (Friday Week 2, 2 PM) |

### 1.3 Sprint Schedule

| Sprint | Dates | Focus Area | Velocity Target |
|--------|-------|------------|-----------------|
| Sprint 0 | Feb 9-20 | Project Setup, Architecture | N/A |
| Sprint 1 | Feb 23-Mar 6 | Authentication & Core | 30 pts |
| Sprint 2 | Mar 9-20 | Product Catalog | 45 pts |
| Sprint 3 | Mar 23-Apr 3 | Cart & Checkout | 40 pts |
| Sprint 4 | Apr 6-17 | Payment & Orders | 50 pts |
| Sprint 5 | Apr 20-May 1 | ERP Integration | 55 pts |
| Sprint 6 | May 4-15 | Multi-Channel | 60 pts |
| Sprint 7 | May 18-29 | Mobile Apps | 65 pts |
| Sprint 8 | Jun 1-12 | Polish, Admin, UAT | 50 pts |

---

## 2. Sprint Planning Process

### 2.1 Pre-Planning Activities

| Activity | Owner | When | Output |
|----------|-------|------|--------|
| Backlog Grooming | PO | Wed before | Refined stories |
| Story Estimation | Team | Wed before | Story points |
| Dependency Check | SM | Thu before | Risk list |
| Capacity Planning | SM | Fri before | Available hours |
| Sprint Goal Draft | PO | Fri before | Proposed goal |

### 2.2 Planning Meeting Agenda

**Part 1: The What (2 hours)**

| Time | Activity | Owner | Output |
|------|----------|-------|--------|
| 0:00-0:15 | Review previous sprint | SM | Lessons learned |
| 0:15-0:30 | Review product roadmap | PO | Context set |
| 0:30-0:45 | Propose sprint goal | PO | Draft goal |
| 0:45-1:30 | Review top backlog items | PO | Candidate stories |
| 1:30-1:45 | Team clarifies questions | Team | Understanding |
| 1:45-2:00 | Confirm sprint goal | All | Sprint goal |

**Part 2: The How (2 hours)**

| Time | Activity | Owner | Output |
|------|----------|-------|--------|
| 0:00-0:30 | Team selects stories | Team | Committed stories |
| 0:30-1:15 | Task breakdown | Team | Task list |
| 1:15-1:45 | Task estimation | Team | Hours estimated |
| 1:45-2:00 | Final commitment | All | Sprint backlog |

### 2.3 Definition of Ready (DoR)

A user story is Ready for sprint if:

| Criterion | Check |
|-----------|-------|
| [ ] Story follows INVEST | Independent, Negotiable, Valuable, Estimable, Small, Testable |
| [ ] Acceptance criteria defined | Clear, specific, testable |
| [ ] Dependencies identified | No blocking dependencies |
| [ ] Story estimated | Team has assigned story points |
| [ ] UI/UX designs available | Mockups linked (if applicable) |
| [ ] Technical approach understood | Team knows how to implement |
| [ ] No external blockers | Third-party approvals, access, etc. |

### 2.4 Definition of Done (DoD)

A user story is Done when:

| Criterion | Check |
|-----------|-------|
| [ ] Code complete | Implementation finished |
| [ ] Code reviewed | Peer review passed |
| [ ] Unit tests written | Coverage ≥ 80% |
| [ ] Unit tests passing | All tests green |
| [ ] Integration tests passing | API tests green |
| [ ] No critical/major bugs | QA verified |
| [ ] QA testing complete | Test cases executed |
| [ ] Documentation updated | Technical docs complete |
| [ ] UI matches design | Design review passed |
| [ ] PO acceptance | PO sign-off obtained |
| [ ] Deployed to staging | In staging environment |

---

## 3. Sprint Planning Templates

### 3.1 Sprint Planning Checklist

```
SPRINT PLANNING CHECKLIST
Sprint: [Number] | Dates: [Start] - [End]

PRE-PLANNING:
□ Backlog groomed
□ Stories estimated
□ Team capacity calculated
□ Room booked / Links ready
□ Board prepared

PLANNING - PART 1 (THE WHAT):
□ Previous sprint reviewed
□ Product roadmap discussed
□ Sprint goal proposed
□ Top backlog items reviewed
□ Questions answered
□ Sprint goal confirmed

PLANNING - PART 2 (THE HOW):
□ Stories selected
□ Tasks broken down
□ Tasks estimated
□ Capacity verified
□ Commitment made
□ Sprint backlog created

POST-PLANNING:
□ Sprint board updated
□ Tickets assigned
□ Sprint started in Jira
□ Communication sent
□ Burndown chart baseline set
```

### 3.2 Sprint Goal Template

```
SPRINT GOAL

Sprint: [Number]
Duration: [Start Date] to [End Date]

GOAL STATEMENT:
[One-sentence description of what we want to achieve this sprint]

OBJECTIVES:
1. [Specific objective 1]
2. [Specific objective 2]
3. [Specific objective 3]

SUCCESS CRITERIA:
- [ ] [Measurable outcome 1]
- [ ] [Measurable outcome 2]
- [ ] [Measurable outcome 3]

RISKS:
- [Risk 1]
- [Risk 2]

COMMITMENT:
We, the development team, commit to achieving this sprint goal
to the best of our ability.

Team Signatures:
_________________  _________________  _________________
```

### 3.3 Sprint Backlog Template

```
SPRINT BACKLOG

Sprint: [Number] | Goal: [Goal Statement]
Dates: [Start] to [End] | Duration: [X] days

CAPACITY:
Team Members: [X]
Available Hours: [X] hours
Story Points Capacity: [X] points

COMMITTED STORIES:

| ID | Story | Points | Tasks | Est Hours | Owner | Status |
|----|-------|--------|-------|-----------|-------|--------|
| | | | | | | |
| | | | | | | |
| | | | | | | |

SUMMARY:
Total Stories: [X]
Total Story Points: [X]
Total Task Hours: [X]
Buffer (10%): [X] hours
```

### 3.4 Task Breakdown Template

```
TASK BREAKDOWN

Story: [Story ID] - [Title]
Story Points: [X]
Owner: [Name]

ACCEPTANCE CRITERIA:
- [Criteria 1]
- [Criteria 2]
- [Criteria 3]

TASKS:

| Task ID | Description | Est Hours | Owner | Status |
|---------|-------------|-----------|-------|--------|
| T1 | [Task description] | 4 | [Name] | To Do |
| T2 | [Task description] | 6 | [Name] | To Do |
| T3 | [Task description] | 3 | [Name] | To Do |
| T4 | [Task description] | 2 | [Name] | To Do |

TOTAL: [X] hours
```

---

## 4. Capacity Planning

### 4.1 Team Capacity Calculation

```
CAPACITY CALCULATION - Sprint [X]

TEAM MEMBER AVAILABILITY:

| Member | Role | Daily Hours | Days Available | Capacity | Notes |
|--------|------|-------------|----------------|----------|-------|
| [Name] | Backend | 6 | 10 | 60 hrs | |
| [Name] | Frontend | 6 | 10 | 60 hrs | |
| [Name] | Mobile | 6 | 8 | 48 hrs | 2 days leave |
| [Name] | QA | 6 | 10 | 60 hrs | |
| [Name] | DevOps | 3 | 10 | 30 hrs | 50% allocation |

TOTAL TEAM CAPACITY: [X] hours

ADJUSTMENTS:
- Sprint ceremonies: -20 hours
- Buffer (10%): -[X] hours
- Technical debt: -10 hours

AVAILABLE CAPACITY FOR STORIES: [X] hours
```

### 4.2 Velocity Tracking

| Sprint | Planned Points | Completed Points | Velocity | Average |
|--------|----------------|------------------|----------|---------|
| Sprint 1 | 30 | | | |
| Sprint 2 | 45 | | | |
| Sprint 3 | 40 | | | |
| Sprint 4 | 50 | | | |
| Sprint 5 | 55 | | | |
| Sprint 6 | 60 | | | |
| Sprint 7 | 65 | | | |
| Sprint 8 | 50 | | | |

---

## 5. Sprint Ceremonies

### 5.1 Daily Standup

**Format:**
```
DAILY STANDUP - [Date] | Sprint [X] Day [Y]

ATTENDEES:
- [Name]
- [Name]
- [Name]

UPDATES:

[Name]:
✓ Yesterday: [What completed]
→ Today: [What doing]
⚠ Blockers: [Any blockers]

[Name]:
✓ Yesterday:
→ Today:
⚠ Blockers:

[Name]:
✓ Yesterday:
→ Today:
⚠ Blockers:

ACTION ITEMS:
- [Action] | Owner: [Name] | Due: [Date]

BLOCKERS TO ESCALATE:
- [Blocker] | Escalate to: [Name]
```

**Rules:**
- Start on time, end on time
- 15 minutes maximum
- Three questions only
- Parking lot for detailed discussions
- Update board immediately after

### 5.2 Sprint Review

**Agenda:**

| Time | Activity | Owner |
|------|----------|-------|
| 0:00-0:10 | Welcome, sprint goal review | PO |
| 0:10-0:40 | Demo of completed stories | Team |
| 0:40-0:70 | Stakeholder feedback | Stakeholders |
| 0:70-0:85 | Review sprint metrics | SM |
| 0:85-0:95 | Product backlog preview | PO |
| 0:95-0:100 | Close and next steps | SM |

**Demo Template:**
```
SPRINT REVIEW - Sprint [X]
Date: [Date] | Attendees: [Names]

SPRINT GOAL: [Goal]

COMPLETED STORIES:
✓ [Story ID] - [Title] - [Demo notes]
✓ [Story ID] - [Title] - [Demo notes]

PARTIAL/DEMO READY:
△ [Story ID] - [Title] - [Status]

NOT COMPLETED:
✗ [Story ID] - [Title] - [Reason]

METRICS:
- Stories Committed: [X]
- Stories Completed: [X]
- Story Points: [X]/[Y]
- Velocity: [X]

STAKEHOLDER FEEDBACK:
- [Feedback item 1]
- [Feedback item 2]

ACTION ITEMS:
- [Action] | Owner | Due

RECORDING: [Link]
```

### 5.3 Sprint Retrospective

**Format:**

```
SPRINT RETROSPECTIVE - Sprint [X]
Date: [Date] | Duration: 60 minutes
Facilitator: [SM Name]

ATTENDEES:
- [Name]
- [Name]
- [Name]

WHAT WENT WELL:
🟢 [Positive item 1]
🟢 [Positive item 2]
🟢 [Positive item 3]

WHAT COULD BE IMPROVED:
🟡 [Improvement item 1]
🟡 [Improvement item 2]
🟡 [Improvement item 3]

ACTION ITEMS:
| Action | Owner | Due | Priority |
|--------|-------|-----|----------|
| [Action 1] | [Name] | [Date] | High |
| [Action 2] | [Name] | [Date] | Medium |
| [Action 3] | [Name] | [Date] | Low |

PREVIOUS ACTION ITEMS REVIEW:
| Action | Status | Notes |
|--------|--------|-------|
| [Previous] | Done | |
| [Previous] | In Progress | |
| [Previous] | Not Started | |

TEAM HEALTH CHECK:
- Engagement: [1-5]
- Collaboration: [1-5]
- Process: [1-5]
- Support: [1-5]

KUDOS:
🌟 [Name] for [achievement]
```

---

## 6. Sprint Tracking

### 6.1 Burndown Chart

```
BURNDOWN CHART - Sprint [X]

Ideal Burndown: ████████████████████
Actual Day 1:   ████████████████████████
Actual Day 3:   ██████████████████████
Actual Day 5:   ████████████████████
Actual Day 7:   ████████████████
Actual Day 10:  ████████

Story Points:
- Start: [X]
- Remaining: [Y]
- Completed: [Z]

TREND: [Ahead/On Track/Behind]
```

### 6.2 Sprint Dashboard Metrics

| Metric | Target | Current | Trend |
|--------|--------|---------|-------|
| Story Completion % | 80% | | |
| Average Story Cycle Time | 3 days | | |
| Defects Found | < 5 | | |
| Blockers | 0 | | |
| Team Happiness | > 4/5 | | |

---

## 7. Sprint Cancellation Policy

### 7.1 Cancellation Criteria

A sprint may be cancelled if:
- Sprint goal becomes obsolete
- Major external blocker (unresolvable)
- Team capacity drops > 50%
- Critical business priority change

### 7.2 Cancellation Process

1. PO proposes cancellation to team
2. Team discusses implications
3. Decision made by consensus
4. SM documents reasons
5. Conduct immediate retrospective
6. Replan next sprint

---

## Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | Feb 4, 2026 | SM | Initial templates |
| 0.2 | Feb 7, 2026 | SM | Ceremonies detailed |
| 1.0 | Feb 8, 2026 | SM | Active baseline |

---

*Document End*
