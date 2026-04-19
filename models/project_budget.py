from odoo import models, fields, api
from odoo.exceptions import ValidationError

class ProjectBudget(models.Model):
    _name = 'core.project.budget'
    _description = 'Project Budget'
    _inherit = ['mail.thread']

    name = fields.Char(required=True, tracking=True)

    project_id = fields.Many2one('core.project', required=True)

    planned_budget = fields.Float(required=True)
    actual_cost = fields.Float(compute='_compute_actual_cost', store=True)

    profit = fields.Float(compute='_compute_profit', store=True)
    performance = fields.Float(compute='_compute_performance', store=True)

    @api.depends('project_id.task_ids.cost')
    def _compute_actual_cost(self):
        for rec in self:
            rec.actual_cost = sum(t.cost for t in rec.project_id.task_ids)

    @api.depends('planned_budget', 'actual_cost')
    def _compute_profit(self):
        for rec in self:
            rec.profit = rec.planned_budget - rec.actual_cost

    @api.depends('planned_budget', 'actual_cost')
    def _compute_performance(self):
        for rec in self:
            if rec.planned_budget:
                rec.performance = (rec.actual_cost / rec.planned_budget) * 100
            else:
                rec.performance = 0

    @api.constrains('planned_budget')
    def _check_budget(self):
        for rec in self:
            if rec.planned_budget <= 0:
                raise ValidationError("Budget must be > 0")