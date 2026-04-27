
from odoo import models, fields, api
from . import student_record
from . import student_record

class StudentRecord(models.Model):
    _name = 'student.record'
    _description = 'Student Records'

    # Task 2a: Fields
    name = fields.Char(string="Name", required=True)
    age = fields.Integer(string="Age")
    active = fields.Boolean(string="Active", default=True)

    # Task 2d: Logic for the button
    def action_deactivate_student(self):
        for record in self:
            record.active = False