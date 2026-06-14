/** @odoo-module **/

import { Component, useState, onWillStart, onMounted, onPatched } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

let chartInstance = null;

export class SalesReturnForm extends Component {
    static template = "sd_sales_return.SalesReturnForm";
    static props = {};

    setup() {
        this.orm = useService("orm");
        this.action = useService("action");
        this.notification = useService("notification");

        this.state = useState({
            partnerId: null,
            partnerName: "",
            returnReason: "",
            notes: "",
            customers: [],
            products: [],
            returnLines: [],
            loading: false,
            step: "select",
            returnId: null,
            returnStats: {
                today_count: 0,
                today_amount: 0,
                pending_count: 0,
                pending_amount: 0,
                total_count: 0,
                total_amount: 0,
                block_today: [],
                block_pending: [],
            },
            chartData: [],
        });

        onWillStart(async () => {
            await Promise.all([
                this.loadCustomers(),
                this.loadReturnStats(),
                this.loadChartData(),
            ]);
        });

        onMounted(() => {
            this.renderChart();
        });

        onPatched(() => {
            if (this.state.step === "select") {
                setTimeout(() => this.renderChart(), 50);
            }
        });
    }

    async loadCustomers() {
        this.state.loading = true;
        try {
            this.state.customers = await this.orm.call(
                "sd.sales.return",
                "get_customers_with_orders",
                [],
            );
        } catch (e) {
            console.error("Failed to load customers:", e);
        }
        this.state.loading = false;
    }

    async loadReturnStats() {
        try {
            this.state.returnStats = await this.orm.call(
                "sd.sales.return",
                "get_return_block_stats",
                [],
            );
        } catch (e) {
            console.error("Failed to load return stats:", e);
        }
    }

    async loadChartData() {
        try {
            this.state.chartData = await this.orm.call(
                "sd.sales.return",
                "get_monthly_return_chart",
                [],
            );
        } catch (e) {
            console.error("Failed to load chart data:", e);
        }
    }

    getBlockBreakdownToday() {
        const blocks = this.state.returnStats.block_today || [];
        if (blocks.length === 0) return "No returns today";
        return blocks.map(b => `${b.name}: ${b.count}`).join(', ');
    }

    getBlockBreakdownPending() {
        const blocks = this.state.returnStats.block_pending || [];
        if (blocks.length === 0) return "No pending";
        return blocks.map(b => `${b.name}: ${b.count}`).join(', ');
    }

    renderChart() {
        const canvas = document.getElementById("sdReturnMonthlyChart");
        if (!canvas || this.state.chartData.length === 0) return;

        if (typeof Chart === "undefined") return;

        if (chartInstance) {
            chartInstance.destroy();
            chartInstance = null;
        }

        const labels = this.state.chartData.map(d => d.label);
        const qtyData = this.state.chartData.map(d => d.qty);
        const amountData = this.state.chartData.map(d => d.amount);
        const countData = this.state.chartData.map(d => d.count);

        chartInstance = new Chart(canvas.getContext("2d"), {
            type: "bar",
            data: {
                labels: labels,
                datasets: [
                    {
                        label: "Return Qty",
                        data: qtyData,
                        backgroundColor: "rgba(41, 128, 185, 0.7)",
                        borderColor: "#2980b9",
                        borderWidth: 1,
                        yAxisID: "y",
                        order: 2,
                    },
                    {
                        label: "Return Amount",
                        data: amountData,
                        type: "line",
                        borderColor: "#c0392b",
                        backgroundColor: "rgba(192, 57, 43, 0.1)",
                        borderWidth: 2,
                        pointRadius: 4,
                        pointBackgroundColor: "#c0392b",
                        fill: true,
                        yAxisID: "y1",
                        order: 1,
                    },
                ],
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                interaction: {
                    mode: "index",
                    intersect: false,
                },
                plugins: {
                    legend: {
                        position: "top",
                        labels: {
                            usePointStyle: true,
                            font: { size: 11 },
                        },
                    },
                    tooltip: {
                        backgroundColor: "#2c3e50",
                        titleFont: { size: 12 },
                        bodyFont: { size: 11 },
                        padding: 10,
                        cornerRadius: 6,
                    },
                },
                scales: {
                    x: {
                        grid: { display: false },
                        ticks: { font: { size: 10 } },
                    },
                    y: {
                        position: "left",
                        title: {
                            display: true,
                            text: "Quantity",
                            font: { size: 11 },
                        },
                        grid: { color: "rgba(0,0,0,0.05)" },
                        ticks: { font: { size: 10 } },
                        beginAtZero: true,
                    },
                    y1: {
                        position: "right",
                        title: {
                            display: true,
                            text: "Amount (BDT)",
                            font: { size: 11 },
                        },
                        grid: { drawOnChartArea: false },
                        ticks: { font: { size: 10 } },
                        beginAtZero: true,
                    },
                },
            },
        });
    }

    async onPartnerSelected(ev) {
        const partnerId = parseInt(ev.target.value);
        if (!partnerId) {
            this.state.partnerId = null;
            this.state.partnerName = "";
            this.state.products = [];
            this.state.returnLines = [];
            return;
        }

        this.state.partnerId = partnerId;
        this.state.partnerName = ev.target.selectedOptions[0].text;
        this.state.loading = true;

        try {
            const result = await this.orm.call(
                "sd.sales.return",
                "get_sold_products",
                [partnerId],
            );

            if (result.length === 0) {
                this.notification.add(
                    `No delivered products found for ${this.state.partnerName}.`,
                    { type: "warning" }
                );
                this.state.products = [];
                this.state.returnLines = [];
            } else {
                this.state.products = result;
                this.state.returnLines = result.map(p => ({
                    ...p,
                    qty_returned: 0,
                }));
                this.state.step = "products";
            }
        } catch (e) {
            console.error("Failed to load products:", e);
            this.notification.add("Failed to load products.", { type: "danger" });
        }

        this.state.loading = false;
    }

    onQtyChange(ev) {
        const idx = parseInt(ev.target.dataset.index);
        const val = parseFloat(ev.target.value) || 0;
        this.state.returnLines[idx].qty_returned = val;
    }

    get selectedLines() {
        return this.state.returnLines.filter(l => l.qty_returned > 0);
    }

    get totalAmount() {
        return this.selectedLines.reduce((sum, l) => sum + (l.qty_returned * l.price_unit), 0);
    }

    formatAmount(value) {
        if (!value) return "0.00";
        return value.toLocaleString("en-BD", {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2,
        });
    }

    goToReview() {
        if (this.selectedLines.length === 0) {
            this.notification.add(
                "Please enter return quantity for at least one product.",
                { type: "warning" }
            );
            return;
        }
        for (const line of this.selectedLines) {
            if (line.qty_returned > line.qty_delivered) {
                this.notification.add(
                    `Return qty for "${line.product_name}" cannot exceed ${line.qty_delivered}.`,
                    { type: "danger" }
                );
                return;
            }
        }
        this.state.step = "review";
    }

    goBack() {
        if (this.state.step === "review") {
            this.state.step = "products";
        } else if (this.state.step === "products") {
            this.state.step = "select";
            this.state.products = [];
            this.state.returnLines = [];
        }
    }

    async submitReturn() {
        this.state.loading = true;
        try {
            const lines = this.selectedLines.map(l => ({
                product_id: l.product_id,
                qty_delivered: l.qty_delivered,
                qty_returned: l.qty_returned,
                qty_invoiced: l.qty_invoiced,
                price_unit: l.price_unit,
                product_uom_id: l.product_uom_id,
                sol_ids: l.sol_ids,
            }));

            const returnId = await this.orm.call(
                "sd.sales.return",
                "create_from_ui",
                [],
                {
                    partner_id: this.state.partnerId,
                    return_reason: this.state.returnReason,
                    notes: this.state.notes,
                    lines: lines,
                },
            );

            this.state.returnId = returnId;
            this.state.step = "success";
            this.loadReturnStats();
            this.loadChartData();
        } catch (e) {
            console.error("Failed to create return:", e);
            this.notification.add(
                e.data?.message || e.message || "Failed to create return.",
                { type: "danger" }
            );
        }
        this.state.loading = false;
    }

    viewReturn() {
        this.action.doAction({
            type: "ir.actions.act_window",
            name: "Sales Return",
            res_model: "sd.sales.return",
            res_id: this.state.returnId,
            view_mode: "form",
            views: [[false, "form"]],
            target: "current",
        });
    }

    newReturn() {
        this.state.partnerId = null;
        this.state.partnerName = "";
        this.state.returnReason = "";
        this.state.notes = "";
        this.state.products = [];
        this.state.returnLines = [];
        this.state.step = "select";
        this.state.returnId = null;
    }
}

registry.category("actions").add("sd_sales_return_form", SalesReturnForm);
