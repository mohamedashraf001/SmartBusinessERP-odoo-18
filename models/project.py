from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Project(models.Model):
    _name = 'core.project'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Project'

    name = fields.Char(default='New',required=True,tracking=True)
    code = fields.Char(readonly=True, default='New')

    @api.model
    def create(self, vals):
        if vals.get('code', 'New') == 'New':
            vals['code'] = self.env['ir.sequence'].next_by_code('core.project.sequence') or 'New'
        return super().create(vals)
    
    company_id = fields.Many2one('core.company', required=True)

    description = fields.Text()

    state = fields.Selection([
        ('draft', 'Draft'),
        ('approved', 'Approved'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled')
    ], default='draft',tracking=True)
    task_ids = fields.One2many('core.task', 'project_id')
    # 🧠 computed
    task_count = fields.Integer(compute="_compute_task_count")

    employee_ids = fields.Many2many('core.employee')
    client_id = fields.Many2one('core.client')

    def _compute_task_count(self):
        for rec in self:
            rec.task_count = len(rec.task_ids)

    # 🔄 actions (workflow)
    def action_approve(self):
        self.state = 'approved'

    def action_start(self):
        self.state = 'in_progress'

    def action_done(self):
        for rec in self:
            if rec.task_ids and not all(t.is_done for t in rec.task_ids):
                raise ValidationError("All tasks must be done before closing project")

            rec.state = 'done'

    def action_cancel(self):
        self.state = 'cancelled'