from odoo import models, fields, api
from datetime import datetime, timedelta
from odoo.exceptions import ValidationError

class Task(models.Model):
    _name = 'core.task'
    _description = 'Task'

    name = fields.Char(required=True)

    project_id = fields.Many2one('core.project', required=True)

    description = fields.Text()

    assigned_to = fields.Char()

    is_done = fields.Boolean(default=False)

    active = fields.Boolean(default=True)

    done_date = fields.Datetime(
        string="done date",
        compute="_compute_done_date",
        store=True
    )

    cost = fields.Float(default=0)
    company_id = fields.Many2one('core.company')

    @api.onchange('project_id')
    def _onchange_project(self):
        self.company_id = self.project_id.company_id
    @api.depends('is_done')
    def _compute_done_date(self):
        for rec in self:
            if rec.is_done:
                if not rec.done_date:
                    rec.done_date = fields.Datetime.now()
            else:
                rec.done_date = False

    def mark_done(self):
        for rec in self:
            rec.is_done = True


    def auto_archive_done_tasks(self):
        limit_date = datetime.now() - timedelta(minutes=2)

        tasks = self.search([
            ('is_done', '=', True),
            ('done_date', '<', limit_date)
        ])

        for task in tasks:
            task.active = False

    @api.constrains('assigned_to')
    def _check_assignment(self):
        for rec in self:
            if rec.is_done and not rec.assigned_to:
                raise ValidationError("Done task must have assigned person")