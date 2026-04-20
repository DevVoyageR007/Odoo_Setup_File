# Error Report: ERR-013

## Module: sd_hr_extension (Phase 13 - HR Extension)

### Error Details

| Field | Value |
|-------|-------|
| **Error ID** | ERR-013 |
| **Date** | 2026-04-19 |
| **Module** | sd_hr_extension |
| **File** | `security/hr_security.xml` |
| **Error Type** | UniqueViolation (duplicate key constraint) |
| **Severity** | Critical (blocks installation) |

### Error Trace

```
psycopg2.errors.UniqueViolation: duplicate key value violates unique constraint "res_groups_name_uniq"
DETAIL: Key (privilege_id, name)=(44, {"en_US": "HR Manager"}) already exists.
```

Occurred at: `custom_addons/sd_hr_extension/security/hr_security.xml:10`

### Root Cause

The `sd_hr_extension` security XML created new `res.groups` records (`HR User`, `HR Manager`) under `sd_core.privilege_sd_hr`. However, `sd_core` already defines these exact groups:
- `sd_core.group_sd_hr_officer` (HR Officer) under `privilege_sd_hr`
- `sd_core.group_sd_hr_manager` (HR Manager) under `privilege_sd_hr`

The combination of `privilege_id` + `name` must be unique, causing the duplicate key violation.

### Secondary Issue

The ACL file (`ir.model.access.csv`) and loan views referenced non-existent group IDs:
- `group_sd_hr_user` → should be `sd_core.group_sd_hr_officer`
- `group_sd_hr_manager` → should be `sd_core.group_sd_hr_manager`
- View buttons used `sd_hr_extension.group_sd_hr_manager` instead of `sd_core.group_sd_hr_manager`

### Resolution

1. **Removed duplicate group creation** — Emptied `security/hr_security.xml` since groups already exist in `sd_core`.
2. **Updated ACL references** — Changed all `group_id:id` values from `group_sd_hr_user`/`group_sd_hr_manager` to `sd_core.group_sd_hr_officer`/`sd_core.group_sd_hr_manager`.
3. **Updated view references** — Changed loan form button `groups` attributes from `sd_hr_extension.group_sd_hr_manager` to `sd_core.group_sd_hr_manager`.

### Files Modified

| File | Change |
|------|--------|
| `security/hr_security.xml` | Removed duplicate group records |
| `security/ir.model.access.csv` | Updated group_id references to sd_core.* |
| `views/hr_loan_views.xml` | Updated groups= attributes to sd_core.* |

### Lesson Learned

Always check `sd_core/security/sd_core_security.xml` for existing groups and privileges before creating new ones in extension modules. The `sd_core` module is the central authority for all SD module groups and categories.