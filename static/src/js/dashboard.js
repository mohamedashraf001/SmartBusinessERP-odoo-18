/** @odoo-module **/

import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";

class BudgetDashboard extends Component {

    setup() {
        this.state = useState({
            budgets: []
        });

        onWillStart(async () => {
            this.state.budgets = await rpc('/budget/dashboard');
        });
    }
}

BudgetDashboard.template = "core_base.BudgetDashboard";

registry.category("actions").add("budget_dashboard", BudgetDashboard);