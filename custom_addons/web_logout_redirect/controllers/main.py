from __future__ import annotations

import logging

from odoo import http
from odoo.http import request
from odoo.addons.web.controllers.session import Session
from odoo.exceptions import AccessDenied
from odoo.tools import config

import werkzeug.exceptions

_logger = logging.getLogger(__name__)


def _logout_redirect(self, redirect: str = '/odoo') -> http.Response:
    """Override logout to redirect to an external configurable URL."""
    request.session.logout(keep_db=True)

    icp = request.env['ir.config_parameter'].sudo()
    enabled = icp.get_param('web_logout_redirect.logout_redirect_enabled') == 'True'
    redirect_url = icp.get_param('web_logout_redirect.logout_redirect_url', default='')

    _logger.info(
        '[web_logout_redirect] enabled=%s | redirect_url=%s | default=%s',
        enabled,
        redirect_url,
        redirect,
    )

    if enabled and redirect_url:
        return request.redirect(redirect_url, 303, local=False)

    return request.redirect(redirect, 303)


# Patch the base Session.logout so it works regardless of which module
# (e.g., http_routing, website) overrides the route.
Session.logout = _logout_redirect
_logger.info('[web_logout_redirect] Patched Session.logout')


class SeamlessLogin(http.Controller):
    """Cross-domain single sign-on entry point for the corporate website.

    The corporate site (e.g. ``spslbd.com``) renders a plain
    ``<form method="POST">`` that the browser submits directly to
    ``/api/seamless_login``. Because the browser navigates top-level to this
    Odoo URL, the request is first-party and Odoo's ``session_id`` cookie is
    accepted and written normally — no CORS or third-party-cookie workaround
    is needed.

    Only ``login`` and ``password`` are POSTed. The database is taken from the
    Odoo server configuration (``odoo.conf`` ``db_name``), never from the
    request body.
    """

    # Origin allow-list used until an admin configures one in Settings.
    _DEFAULT_ALLOWED_ORIGINS: tuple[str, ...] = (
        'https://spslbd.com',
        'https://www.spslbd.com',
        'http://localhost:3000',
    )
    # Corporate login page the browser is bounced back to on failure.
    _DEFAULT_CORP_LOGIN_URL: str = 'https://spslbd.com/sign-in'

    @http.route(
        '/api/seamless_login',
        type='http', auth='public', methods=['POST'], csrf=False,
    )
    def seamless_login(
        self, login: str = '', password: str = '', **kwargs,
    ) -> http.Response:
        icp = request.env['ir.config_parameter'].sudo()

        # --- SECURITY: the request must originate from an allowed site ----
        if not self._origin_allowed(icp):
            _logger.warning(
                '[seamless_login] blocked origin=%r remote=%s',
                request.httprequest.headers.get('Origin'),
                request.httprequest.remote_addr,
            )
            raise werkzeug.exceptions.Forbidden(
                "Login requests from this origin are not allowed."
            )

        # --- DATABASE: from odoo.conf (db_name), never from the POST -------
        db = self._resolve_db()
        if not db:
            _logger.warning('[seamless_login] no database configured')
            return self._failure(icp, 'server_error')

        if not login or not password:
            return self._failure(icp, 'invalid_credentials')

        # --- AUTHENTICATE (v19 API: env + credential dict) ----------------
        # NOTE: the v17 ``authenticate(db, login, password)`` signature does
        # NOT exist in Odoo 19 and would raise TypeError on every call.
        credential = {'login': login, 'password': password, 'type': 'password'}
        try:
            request.session.authenticate(request.env, credential)
        except AccessDenied:
            # Collapse unknown-user / wrong-password into one message so the
            # endpoint cannot be used as a user-enumeration oracle.
            _logger.info(
                '[seamless_login] denied login=%r remote=%s',
                login, request.httprequest.remote_addr,
            )
            return self._failure(icp, 'invalid_credentials')
        except Exception:
            _logger.exception(
                '[seamless_login] error authenticating login=%r', login,
            )
            return self._failure(icp, 'server_error')

        # ``request.env.uid`` stays None while the account still requires MFA
        # (the session is only partially finalized in that case).
        if not request.env.uid:
            _logger.info('[seamless_login] mfa required login=%r', login)
            return self._failure(icp, 'mfa_required')

        _logger.info(
            '[seamless_login] success login=%r db=%s remote=%s',
            login, db, request.httprequest.remote_addr,
        )
        return request.redirect('/web')

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------
    def _resolve_db(self) -> str:
        """Return the database configured in ``odoo.conf`` (``db_name``).

        ``db_filter`` intersects the live database list with ``config['db_name']``
        (and ``dbfilter`` if set), so resolving through it is equivalent to
        "take the db from the conf", while also rejecting anything that is not
        actually allowed. The value never comes from the request body.
        """
        # Under auth='public' the session is already bound to the conf db.
        db = request.session.db
        if not db:
            allowed = http.db_filter(http.db_list(force=True))
            db = allowed[0] if len(allowed) == 1 else ''
        if not db:
            conf_dbs = config.get('db_name') or []
            db = conf_dbs[0] if conf_dbs else ''
        if db and db not in http.db_filter([db]):
            _logger.warning('[seamless_login] db %r rejected by dbfilter', db)
            return ''
        return db

    def _allowed_origins(self, icp) -> list[str]:
        raw = icp.get_param(
            'web_logout_redirect.seamless_login_allowed_origins', default='',
        )
        origins = [origin.strip() for origin in raw.split(',') if origin.strip()]
        return origins or list(self._DEFAULT_ALLOWED_ORIGINS)

    def _origin_allowed(self, icp) -> bool:
        # Browsers always send `Origin` on cross-site POST requests.
        origin = request.httprequest.headers.get('Origin')
        return bool(origin) and origin in self._allowed_origins(icp)

    def _failure(self, icp, error: str) -> http.Response:
        """Redirect back to the corporate login page with an error code.

        The destination is read only from an admin-configured system parameter
        (never from the POST body) so the endpoint cannot be abused as an
        open redirect.
        """
        corp_url = icp.get_param(
            'web_logout_redirect.seamless_login_url',
            default=self._DEFAULT_CORP_LOGIN_URL,
        )
        return request.redirect_query(
            corp_url, query={'error': error}, code=303, local=False,
        )
