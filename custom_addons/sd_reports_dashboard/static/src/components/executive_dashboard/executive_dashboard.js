/** @odoo-module **/

import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class ExecutiveDashboard extends Component {
    static template = "sd_reports_dashboard.ExecutiveDashboard";
    static props = {};

    setup() {
        this.orm = useService("orm");
        this.action = useService("action");

        this.state = useState({
            period: 'month',
            data: null,
            loading: true,
        });

        onWillStart(async () => {
            await this.loadDashboardData();
        });
    }

    async loadDashboardData() {
        this.state.loading = true;
        try {
            this.state.data = await this.orm.call(
                "sd.executive.dashboard",
                "get_dashboard_data",
                [this.state.period],
            );
        } catch (error) {
            console.error("Failed to load dashboard data:", error);
        }
        this.state.loading = false;
    }

    async onPeriodChange(period) {
        this.state.period = period;
        await this.loadDashboardData();
    }

    formatNumber(value) {
        return value !== undefined && value !== null ? value.toLocaleString() : '0';
    }

    formatPercent(value) {
        return `${value >= 0 ? '+' : ''}${(value || 0).toFixed(1)}%`;
    }

    getGrowthClass(value) {
        return value >= 0 ? 'text-success' : 'text-danger';
    }

    getAgingPercent(receivables, bucket) {
        const total = receivables.total || 0;
        if (total === 0) return 0;
        const value = receivables.aging[bucket] || 0;
        return Math.max((value / total) * 100, 0).toFixed(1);
    }

    openSalesOrders() {
        this.action.doAction({
            type: 'ir.actions.act_window',
            name: 'Sales Orders',
            res_model: 'sale.order',
            view_mode: 'tree,form',
            domain: [['state', 'in', ['sale', 'done']]],
        });
    }

    openReceivables() {
        this.action.doAction({
            type: 'ir.actions.act_window',
            name: 'Receivables',
            res_model: 'account.move',
            view_mode: 'tree,form',
            domain: [
                ['move_type', '=', 'out_invoice'],
                ['state', '=', 'posted'],
                ['payment_state', 'in', ['not_paid', 'partial']],
            ],
        });
    }
}

registry.category("actions").add("sd_executive_dashboard", ExecutiveDashboard);