# usl_attendances — Enhanced Attendance UI

**Version:** 19.0.1.0.2
**Category:** UniSoft/HR
**License:** AGPL-3
**Author:** UniSoft Systems Limited

---

## Purpose

Production-ready attendance dashboard with enhanced views for Odoo 19 CE.
Provides a modern, responsive employee attendance management experience.

---

## Features

- **Enhanced List View:** Color-coded status (Checked Out / Working), inline
  editing, avatar widget
- **Enhanced Kanban View:** Grouped by employee with IN/OUT badge showing
  worked hours
- **Enhanced Search:** Missing Check-Out filter, By Department grouping
- **Attendance Dashboard:** OWL-based interactive dashboard with:
  - KPI cards: Total, Present, Absent, Late, On Leave employees
  - Worked hours and attendance rate
  - Color-coded attendance matrix per employee per day
  - Date range filters: today, yesterday, this week, this month, last 7/30 days
- **Late Detection:** Automatically flags check-ins after 9:15 AM
- **Leave Integration:** Reads `hr.leave` for accurate absence tracking
- **Validation:** Check-out must be after check-in; attendance date >= employee joining date

---

## Models

| Model | Type | Description |
|-------|------|-------------|
| `hr.attendance` | Inherit | Adds `attendance_status` computed field, date validation |
| `hr.attendance.dashboard` | Transient | Dashboard data provider (single RPC) |

---

## Dependencies

- `hr_attendance` (Odoo Community Edition)
