from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Company(models.Model):
    _name = 'core.company'
    _description = 'Company'

    name = fields.Char(required=True)
    owner = fields.Char()
    email = fields.Char()
    active = fields.Boolean(default=True)

    # 🧠 computed field
    name_upper = fields.Char(compute="_compute_name_upper", store=True)

    project_ids = fields.One2many('core.project', 'company_id')
    project_count = fields.Integer(compute="_compute_project_count")
    task_count = fields.Integer(compute="_compute_stats")
    done_task_count = fields.Integer(compute="_compute_stats")

    def _compute_stats(self):
        for rec in self:
            rec.project_count = self.env['core.project'].search_count([
                ('company_id', '=', rec.id)
            ])

            rec.task_count = self.env['core.task'].search_count([])

            rec.done_task_count = self.env['core.task'].search_count([
                ('is_done', '=', True)
            ])

    def _compute_project_count(self):
        for rec in self:
            rec.project_count = len(rec.project_ids)

    def action_view_projects(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Projects',
            'res_model': 'core.project',
            'view_mode': 'list,form',
            'domain': [('company_id', '=', self.id)],
        }

    def action_view_tasks(self):
        """دالة لفتح جميع المهام"""
        return {
            'type': 'ir.actions.act_window',
            'name': 'Tasks',
            'res_model': 'core.task',
            'view_mode': 'list,form',
            'domain': [('company_id', '=', self.id)],
            'target': 'current',
        }

    def action_view_done_tasks(self):
        """دالة لفتح المهام المكتملة فقط"""
        return {
            'type': 'ir.actions.act_window',
            'name': 'Done Tasks',
            'res_model': 'core.task',
            'view_mode': 'list,form',
            'domain': [('company_id', '=', self.id), ('is_done', '=', True)],
            'target': 'current',
        }
    @api.depends('name')
    def _compute_name_upper(self):
        for rec in self:
            rec.name_upper = (rec.name or '').upper()

    # ⚡ onchange
    @api.onchange('owner')
    def _onchange_owner(self):
        if self.owner:
            self.email = f"{self.owner.replace(' ', '').lower()}@company.com"

    # 🛑 constraint
    @api.constrains('email')
    def _check_email(self):
        for rec in self:
            if rec.email and '@' not in rec.email:
                raise ValidationError("Email must contain @")

    employee_count = fields.Integer(compute="_compute_kpis")
    client_count = fields.Integer(compute="_compute_kpis")
    invoice_count = fields.Integer(compute="_compute_kpis")

    def _compute_kpis(self):
        for rec in self:
            rec.employee_count = self.env['core.employee'].search_count([])
            rec.client_count = self.env['core.client'].search_count([])
            rec.invoice_count = self.env['core.invoice'].search_count([])