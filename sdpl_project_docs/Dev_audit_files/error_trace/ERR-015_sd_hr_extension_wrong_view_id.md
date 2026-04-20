# Error Report: ERR-015

## Module: sd_hr_extension (Phase 13 - HR Extension)

### Error Details

| Field | Value |
|-------|-------|
| **Error ID** | ERR-015 |
| **Date** | 2026-04-19 |
| **Module** | sd_hr_extension |
| **File** | `views/hr_attendance_views.xml` |
| **Error Type** | ValueError (External ID not found) |
| **Severity** | Critical (blocks installation) |

### Error Trace

```
ValueError: External ID not found in the system: hr_attendance.hr_attendance_view_list
```

### Root Cause

The attendance list view inherited `hr_attendance.hr_attendance_view_list` which does not exist. In Odoo 19's `hr_attendance` module, the tree/list view external ID is `hr_attendance.view_attendance_tree`, not `hr_attendance.hr_attendance_view_list`.

### Resolution

Changed `ref="hr_attendance.hr_attendance_view_list"` to `ref="hr_attendance.view_attendance_tree"` in `views/hr_attendance_views.xml`.

### Lesson Learned

Always verify external IDs by searching the actual addon's XML files before referencing them in inherited views. Odoo module view IDs vary between versions.