# Error Report: ERR-014

## Module: sd_hr_extension (Phase 13 - HR Extension)

### Error Details

| Field | Value |
|-------|-------|
| **Error ID** | ERR-014 |
| **Date** | 2026-04-19 |
| **Module** | sd_hr_extension |
| **File** | `data/leave_types_data.xml` |
| **Error Type** | ValueError (Invalid field) |
| **Severity** | Critical (blocks installation) |

### Error Trace

```
ValueError: Invalid field 'allocation_type' in 'hr.leave.type'
```

Occurred at: `custom_addons/sd_hr_extension/data/leave_types_data.xml:4`

### Root Cause

The leave types data XML used `allocation_type` field which does not exist on `hr.leave.type` in Odoo 19. This was a legacy field from older Odoo versions.

In Odoo 19, `hr.leave.type` uses:
- `requires_allocation` (Boolean) — whether allocation is needed
- `employee_requests` (Boolean) — whether employees can request
- `leave_validation_type` (Selection: 'hr', 'manager', 'both') — leave approval flow
- `allocation_validation_type` (Selection: 'officer', 'manager', 'set', 'fixed') — allocation approval flow

### Resolution

Replaced all `allocation_type` fields with correct Odoo 19 fields:
- `requires_allocation` = True
- `employee_requests` = True
- `leave_validation_type` = 'hr' or 'manager'
- `allocation_validation_type` = 'manager'

### Files Modified

| File | Change |
|------|--------|
| `data/leave_types_data.xml` | Replaced `allocation_type` with Odoo 19 compatible fields |

### Lesson Learned

Always verify model field names against the actual Odoo version's model definition before creating data records. Fields change between major Odoo versions.