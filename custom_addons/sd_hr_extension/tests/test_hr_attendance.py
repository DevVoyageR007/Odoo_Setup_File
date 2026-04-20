# -*- coding: utf-8 -*-

from odoo.tests import common
from datetime import datetime


class TestHrAttendance(common.TransactionCase):

    def setUp(self):
        super().setUp()
        self.employee = self.env['hr.employee'].create({
            'name': 'Attendance Test Employee',
        })

    def test_actual_hours_calculation(self):
        """Actual hours should compute from check-in/check-out."""
        attendance = self.env['hr.attendance'].create({
            'employee_id': self.employee.id,
            'check_in': datetime(2026, 1, 15, 9, 0, 0),
            'check_out': datetime(2026, 1, 15, 17, 0, 0),
        })
        self.assertAlmostEqual(attendance.actual_hours, 8.0, places=1)

    def test_overtime_calculation(self):
        """Overtime = actual_hours - scheduled_hours when positive."""
        attendance = self.env['hr.attendance'].create({
            'employee_id': self.employee.id,
            'check_in': datetime(2026, 1, 15, 9, 0, 0),
            'check_out': datetime(2026, 1, 15, 19, 0, 0),
        })
        self.assertAlmostEqual(attendance.overtime_hours, 3.0, places=1)

    def test_no_overtime(self):
        """No overtime when actual < scheduled."""
        attendance = self.env['hr.attendance'].create({
            'employee_id': self.employee.id,
            'check_in': datetime(2026, 1, 15, 9, 0, 0),
            'check_out': datetime(2026, 1, 15, 16, 0, 0),
        })
        self.assertEqual(attendance.overtime_hours, 0)

    def test_late_arrival(self):
        """Late arrival after 9:15 AM should be flagged."""
        attendance = self.env['hr.attendance'].create({
            'employee_id': self.employee.id,
            'check_in': datetime(2026, 1, 15, 9, 30, 0),
            'check_out': datetime(2026, 1, 15, 17, 0, 0),
        })
        self.assertTrue(attendance.is_late)
        self.assertGreater(attendance.late_hours, 0)

    def test_on_time(self):
        """On-time arrival should not be flagged as late."""
        attendance = self.env['hr.attendance'].create({
            'employee_id': self.employee.id,
            'check_in': datetime(2026, 1, 15, 8, 55, 0),
            'check_out': datetime(2026, 1, 15, 17, 0, 0),
        })
        self.assertFalse(attendance.is_late)

    def test_attendance_status_present(self):
        """6+ hours should be present."""
        attendance = self.env['hr.attendance'].create({
            'employee_id': self.employee.id,
            'check_in': datetime(2026, 1, 15, 9, 0, 0),
            'check_out': datetime(2026, 1, 15, 17, 0, 0),
        })
        self.assertEqual(attendance.attendance_status, 'present')

    def test_attendance_status_half_day(self):
        """3-6 hours should be half day."""
        attendance = self.env['hr.attendance'].create({
            'employee_id': self.employee.id,
            'check_in': datetime(2026, 1, 15, 9, 0, 0),
            'check_out': datetime(2026, 1, 15, 14, 0, 0),
        })
        self.assertEqual(attendance.attendance_status, 'half_day')

    def test_attendance_date_extracted(self):
        """Attendance date should be extracted from check_in."""
        attendance = self.env['hr.attendance'].create({
            'employee_id': self.employee.id,
            'check_in': datetime(2026, 1, 15, 9, 0, 0),
            'check_out': datetime(2026, 1, 15, 17, 0, 0),
        })
        self.assertEqual(str(attendance.attendance_date), '2026-01-15')