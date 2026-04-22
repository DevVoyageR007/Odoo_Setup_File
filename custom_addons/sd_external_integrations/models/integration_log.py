# -*- coding: utf-8 -*-

import json
import logging

from odoo import api, fields, models

_logger = logging.getLogger(__name__)


class IntegrationLog(models.Model):
    """Integration API Call Log for monitoring and debugging."""
    _name = 'sd.integration.log'
    _description = 'Integration Log'
    _order = 'create_date desc'

    name = fields.Char(string='Reference', required=True)
    integration_id = fields.Many2one(
        'sd.integration.config', string='Integration',
    )
    company_id = fields.Many2one(
        'res.company', string='Company',
        default=lambda self: self.env.company,
    )

    request_method = fields.Selection([
        ('GET', 'GET'),
        ('POST', 'POST'),
        ('PUT', 'PUT'),
        ('DELETE', 'DELETE'),
    ], string='Method')
    request_url = fields.Char(string='Request URL')
    request_headers = fields.Text(string='Request Headers')
    request_body = fields.Text(string='Request Body')

    response_status = fields.Integer(string='HTTP Status')
    response_body = fields.Text(string='Response Body')
    response_time_ms = fields.Integer(string='Response Time (ms)')

    state = fields.Selection([
        ('success', 'Success'),
        ('failure', 'Failure'),
        ('timeout', 'Timeout'),
    ], string='Status')

    error_message = fields.Text(string='Error')
    duration = fields.Float(string='Duration (s)', compute='_compute_duration')

    @api.depends('response_time_ms')
    def _compute_duration(self):
        for rec in self:
            rec.duration = (rec.response_time_ms or 0) / 1000.0

    @api.model
    def log_request(self, integration, method, url, request_body=None,
                    response_status=None, response_body=None,
                    response_time_ms=None, error=None):
        """Log an API request for monitoring.

        :param integration: sd.integration.config record
        :param method: HTTP method
        :param url: Request URL
        :param request_body: Request body text
        :param response_status: HTTP status code
        :param response_body: Response body text
        :param response_time_ms: Response time in milliseconds
        :param error: Error message if failed
        :returns: sd.integration.log record
        """
        state = 'success'
        if error:
            state = 'failure'
        elif response_status and response_status >= 400:
            state = 'failure'
        elif response_status == 408:
            state = 'timeout'

        return self.create({
            'name': f"{method} {url}",
            'integration_id': integration.id,
            'request_method': method,
            'request_url': url,
            'request_body': request_body,
            'response_status': response_status,
            'response_body': response_body,
            'response_time_ms': response_time_ms,
            'state': state,
            'error_message': error,
        })