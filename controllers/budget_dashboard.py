from odoo import http
from odoo.http import request

class BudgetDashboardController(http.Controller):

    @http.route('/budget/dashboard', type='json', auth='user')
    def get_dashboard(self):

        budgets = request.env['core.project.budget'].search([])

        result = []
        for b in budgets:
            result.append({
                'name': b.name,
                'budget': b.planned_budget,
                'cost': b.actual_cost,
                'profit': b.profit,
                'performance': b.performance,
            })

        return result