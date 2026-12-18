# USL Login Theme

UniSoft branded **split-screen login page** for Odoo 19 — migrated from the
previous project's `muk_web_theme` login extension into a fully isolated
module. Presentation only: **no models, no controllers, no JavaScript, no
business logic.**

## What it does

| Piece | File | Target |
|---|---|---|
| Favicon | `views/login_templates.xml` → `login_favicon` | inherits `web.frontend_layout` (prio 16) |
| Split-screen shell (branding panel + login stage) | `views/login_templates.xml` → `login_split_screen` | inherits `web.login_layout` (prio 30) |
| Card chrome (title, remember-me/forgot row, help line) | `views/login_templates.xml` → `login_card_chrome` | inherits `web.login` (prio 99) |
| Styling | `static/src/scss/login.scss` | `web.assets_frontend` bundle |
| Logo / favicon images | `static/img/unisoft.png`, `static/description/icon.png` | copied from the previous project |

## Safety properties

- The login form itself is **never replaced** — the split-screen view renders
  the original `web.login_layout` content verbatim via `t-out="0"`, so CSRF,
  redirect handling, OAuth/passkey buttons, multi-db selector, user-switch and
  `auth_signup` links (signup / reset password) are core-rendered and untouched.
- All CSS is scoped under `body:has(.usl-login-shell)` (auth pages only) or
  `body:has(.o_database_list):not(:has(.usl-login-shell))` (database manager
  page only). Nothing can leak into the backend, portal or website.
- Works with and without the `website` module: priority 30 applies after
  `website.login_layout` (priority 20) if that module is ever installed, and
  the SCSS hides website chrome only on auth pages.
- Deliberately **excluded** from the old implementation (behavioral, not
  design): `login_redirect.js` (post-login landing manipulation), the login
  transition overlay (`login_transition.js`, `transition_overlay.xml`,
  `usl_transition.js`) which patches the backend `WebClient`.

## Install / upgrade

```bash
./odoo-bin -c odoo.conf -d unisoft -i usl_login_theme   # first install
./odoo-bin -c odoo.conf -d unisoft -u usl_login_theme   # upgrade
```

Only `web` is required as a dependency. Uninstalling the module restores the
stock Odoo login page completely (the three inherited views and the asset
record are removed with it).
