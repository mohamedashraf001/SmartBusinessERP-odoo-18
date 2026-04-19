from odoo import models, fields, api
from datetime import timedelta

class ServiceRequest(models.Model):
    _name = 'core.service.request'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Service Request'

    name = fields.Char(default='New', readonly=True)
    title = fields.Char(required=True, tracking=True)

    requester_id = fields.Many2one('res.users', default=lambda self: self.env.user)
    assigned_id = fields.Many2one('res.users')

    priority = fields.Selection([
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent')
    ], default='medium', tracking=True)

    state = fields.Selection([
        ('draft', 'Draft'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled')
    ], default='draft', tracking=True)

    description = fields.Text()

    deadline = fields.Datetime(compute="_compute_deadline", store=True)
    is_late = fields.Boolean(compute="_compute_is_late")

    # =====================
    # SEQUENCE (important)
    # =====================
    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('core.service.request')
        return super().create(vals)

    # =====================
    # SLA LOGIC
    # =====================
    @api.depends('priority', 'create_date')
    def _compute_deadline(self):
        for rec in self:
            base = rec.create_date or fields.Datetime.now()

            hours = {
                'low': 72,
                'medium': 48,
                'high': 24,
                'urgent': 4
            }

            rec.deadline = base + timedelta(hours=hours.get(rec.priority, 48))

    @api.depends('deadline')
    def _compute_is_late(self):
        for rec in self:
            rec.is_late = rec.deadline < fields.Datetime.now() if rec.deadline else False

    # =====================
    # WORKFLOW ACTIONS
    # =====================
    def action_start(self):
        self.state = 'in_progress'

    def action_done(self):
        self.state = 'done'

    def action_cancel(self):
        self.state = 'cancelled'