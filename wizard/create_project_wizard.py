from odoo import models, fields

class CreateProjectWizard(models.TransientModel):
    _name = 'create.project.wizard'
    _description = 'Create Project Wizard'

    name = fields.Char()
    company_id = fields.Many2one('res.company')
    description = fields.Text()

    def action_create_project(self):
        project = self.env['core.project'].create({
            'name': self.name,
            'company_id': self.company_id.id,
            'description': self.description,
        })

        return {
            'type': 'ir.actions.act_window',
            'res_model': 'core.project',
            'res_id': project.id,
            'view_mode': 'form',
        }