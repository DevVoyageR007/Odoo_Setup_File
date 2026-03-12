# -*- coding: utf-8 -*-
"""
Controllers module - Smart Distribution Core.

This module provides HTTP controllers for SD modules.
"""
from odoo import http
from odoo.http import request, Response
import json


class MainController(http.Controller):
    """
    Main Controller for Smart Distribution Core.
    
    Provides HTTP endpoints for core functionality.
    """

    @http.route('/sd_core/test', type='http', auth='public', methods=['GET'])
    def test(self, **kwargs):
        """Test endpoint to verify module is working."""
        return Response(
            json.dumps({'status': 'success', 'message': 'Smart Distribution Core is working'}),
            content_type='application/json'
        )

    @http.route('/sd_core/health', type='http', auth='public', methods=['GET'])
    def health_check(self, **kwargs):
        """Health check endpoint."""
        return Response(
            json.dumps({
                'status': 'healthy',
                'module': 'sd_core',
                'version': '19.0.1.0.0'
            }),
            content_type='application/json'
        )

    @http.route('/sd_core/company/info', type='http', auth='user', methods=['GET'])
    def company_info(self, **kwargs):
        """Get current company information."""
        company = request.env.company
        data = {
            'id': company.id,
            'name': company.name,
            'currency': company.currency_id.name if company.currency_id else None,
            'country': company.country_id.code if company.country_id else None,
        }
        return Response(
            json.dumps(data),
            content_type='application/json'
        )