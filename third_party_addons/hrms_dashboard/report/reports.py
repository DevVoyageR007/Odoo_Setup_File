# -*- coding: utf-8 -*-
from odoo import api, fields, models


class ReportSalaryCertificate(models.AbstractModel):
    """Salary Certificate Report - renders employee details as PDF."""
    _name = 'report.hrms_dashboard.report_salary_certificate'

    @api.model
    def _get_report_values(self, docids=None, data=None):
        docs = self.env['hr.employee'].browse(docids)
        return {
            'docs': docs,
            'today': fields.Date.today(),
        }


class ReportKPI(models.AbstractModel):
    """KPI Report - fetches gamification goals for the employee."""
    _name = 'report.hrms_dashboard.report_kpi'

    @api.model
    def _get_report_values(self, docids=None, data=None):
        employees = self.env['hr.employee'].browse(docids)
        result_employees = []
        for employee in employees:
            goals = []
            user = employee.user_id
            if user:
                goal_objs = self.env['gamification.goal'].search([
                    ('user_id', '=', user.id),
                ], order='create_date desc')
                for g in goal_objs:
                    goals.append({
                        'name': g.definition_id.name if g.definition_id else g.name,
                        'definition': g.definition_id.description or '',
                        'target': g.target_goal or 0,
                        'current': g.current or 0,
                        'progress': g.completeness or 0,
                    })
            result_employees.append({
                'employee': employee,
                'goals': goals,
            })
        if len(result_employees) == 1:
            return {
                'doc_ids': docids,
                'employee': result_employees[0]['employee'],
                'goals': result_employees[0]['goals'],
                'today': fields.Date.today(),
            }
        return {
            'doc_ids': docids,
            'employees': result_employees,
            'today': fields.Date.today(),
        }
