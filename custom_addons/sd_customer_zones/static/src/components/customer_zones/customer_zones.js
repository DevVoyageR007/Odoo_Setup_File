/** @odoo-module **/

import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class CustomerZones extends Component {
    static template = "sd_customer_zones.CustomerZones";
    static props = {};

    // Professional dark accent palette (12 colors)
    static BLOCK_COLORS = [
        '#34495e', '#c0392b', '#d35400', '#f39c12', '#2980b9',
        '#8e44ad', '#e67e22', '#16a085', '#2c3e8c', '#9b59b6',
        '#27ae60', '#6c5ce7',
    ];

    setup() {
        this.orm = useService("orm");
        this.action = useService("action");

        this.state = useState({
            view: "blocks",
            blocks: [],
            selectedBlock: null,
            allContacts: [],
            searchQuery: "",
            loading: true,
            summaryStats: {
                totalContacts: 0,
                todayInvoices: 0,
                todayAmount: 0,
                totalInvoices: 0,
                totalAmount: 0,
            },
        });

        onWillStart(async () => {
            await this.loadBlocks();
        });
    }

    get filteredContacts() {
        const q = this.state.searchQuery.toLowerCase().trim();
        if (!q) return this.state.allContacts;
        return this.state.allContacts.filter(c =>
            c.name.toLowerCase().includes(q) ||
            (c.phone && c.phone.toLowerCase().includes(q)) ||
            (c.email && c.email.toLowerCase().includes(q)) ||
            (c.block_area_id && c.block_area_id[1].toLowerCase().includes(q))
        );
    }

    getBlockAccentColor(index) {
        return CustomerZones.BLOCK_COLORS[index % CustomerZones.BLOCK_COLORS.length];
    }

    onSearchInput(ev) {
        this.state.searchQuery = ev.target.value;
    }

    async loadBlocks() {
        this.state.loading = true;
        try {
            this.state.blocks = await this.orm.searchRead(
                "sd.block.area",
                [["active", "=", true]],
                ["name", "code", "partner_count", "block_sales_person"],
                { order: "name" },
            );

            // Load invoice stats per block
            if (this.state.blocks.length > 0) {
                const blockIds = this.state.blocks.map(b => b.id);

                // Get all active partners grouped by block
                const partners = await this.orm.searchRead(
                    "res.partner",
                    [["block_area_id", "in", blockIds]],
                    ["id", "block_area_id"],
                    { limit: 5000 },
                );

                // Map partnerId -> blockId
                const partnerBlockMap = {};
                const partnersByBlock = {};
                for (const p of partners) {
                    const bid = p.block_area_id[0];
                    partnerBlockMap[p.id] = bid;
                    if (!partnersByBlock[bid]) partnersByBlock[bid] = [];
                    partnersByBlock[bid].push(p.id);
                }

                const allPartnerIds = Object.keys(partnerBlockMap).map(Number);

                if (allPartnerIds.length > 0) {
                    // All-time invoices
                    const allInvoices = await this.orm.searchRead(
                        "account.move",
                        [
                            ["move_type", "=", "out_invoice"],
                            ["state", "=", "posted"],
                            ["partner_id", "in", allPartnerIds],
                        ],
                        ["partner_id", "amount_total_signed"],
                        { limit: 10000 },
                    );

                    // Build block invoice stats
                    const blockInvoiceMap = {};
                    for (const bid of blockIds) {
                        blockInvoiceMap[bid] = { invoiceCount: 0, invoiceTotal: 0, todayCount: 0, todayTotal: 0 };
                    }
                    for (const inv of allInvoices) {
                        const pid = inv.partner_id[0];
                        const bid = partnerBlockMap[pid];
                        if (bid && blockInvoiceMap[bid]) {
                            blockInvoiceMap[bid].invoiceCount += 1;
                            blockInvoiceMap[bid].invoiceTotal += inv.amount_total_signed;
                        }
                    }

                    // Today's invoices
                    const today = new Date().toISOString().split("T")[0];
                    const todayInvoices = await this.orm.searchRead(
                        "account.move",
                        [
                            ["move_type", "=", "out_invoice"],
                            ["state", "=", "posted"],
                            ["partner_id", "in", allPartnerIds],
                            ["invoice_date", "=", today],
                        ],
                        ["partner_id", "amount_total_signed"],
                        { limit: 10000 },
                    );
                    for (const inv of todayInvoices) {
                        const pid = inv.partner_id[0];
                        const bid = partnerBlockMap[pid];
                        if (bid && blockInvoiceMap[bid]) {
                            blockInvoiceMap[bid].todayCount += 1;
                            blockInvoiceMap[bid].todayTotal += inv.amount_total_signed;
                        }
                    }

                    // Merge invoice stats into block objects
                    this.state.blocks = this.state.blocks.map((b, idx) => ({
                        ...b,
                        colorIndex: idx,
                        ...blockInvoiceMap[b.id],
                    }));
                }
            }
        } catch (e) {
            console.error("Failed to load blocks:", e);
        }
        this.state.loading = false;
    }

    async selectBlock(block) {
        this.state.loading = true;
        this.state.selectedBlock = block;
        this.state.searchQuery = "";
        this.state.allContacts = [];
        this.state.view = "block_detail";

        try {
            await this._loadContacts([["block_area_id", "=", block.id]]);
        } catch (e) {
            console.error("Failed to load block detail:", e);
        }
        this.state.loading = false;
    }

    async _loadContacts(domain) {
        const contacts = await this.orm.searchRead(
            "res.partner",
            domain,
            ["name", "phone", "email", "block_area_id", "is_company"],
            { order: "name", limit: 200 },
        );

        if (contacts.length === 0) {
            this.state.allContacts = [];
            this.state.summaryStats = {
                totalContacts: 0, todayInvoices: 0, todayAmount: 0,
                totalInvoices: 0, totalAmount: 0,
            };
            return;
        }

        const partnerIds = contacts.map(c => c.id);

        // Fetch all-time invoice stats per partner
        const allInvoices = await this.orm.searchRead(
            "account.move",
            [
                ["move_type", "=", "out_invoice"],
                ["state", "=", "posted"],
                ["partner_id", "in", partnerIds],
            ],
            ["partner_id", "amount_total_signed"],
            { limit: 5000 },
        );

        // Build all-time stats map
        const statsMap = {};
        for (const inv of allInvoices) {
            const pid = inv.partner_id[0];
            if (!statsMap[pid]) {
                statsMap[pid] = { invoiceCount: 0, invoiceTotal: 0, todayCount: 0, todayTotal: 0 };
            }
            statsMap[pid].invoiceCount += 1;
            statsMap[pid].invoiceTotal += inv.amount_total_signed;
        }

        // Fetch today's invoices
        const today = new Date().toISOString().split("T")[0];
        const todayInvoices = await this.orm.searchRead(
            "account.move",
            [
                ["move_type", "=", "out_invoice"],
                ["state", "=", "posted"],
                ["partner_id", "in", partnerIds],
                ["invoice_date", "=", today],
            ],
            ["partner_id", "amount_total_signed"],
            { limit: 5000 },
        );

        for (const inv of todayInvoices) {
            const pid = inv.partner_id[0];
            if (statsMap[pid]) {
                statsMap[pid].todayCount += 1;
                statsMap[pid].todayTotal += inv.amount_total_signed;
            }
        }

        // Merge stats into contacts
        this.state.allContacts = contacts.map(c => {
            const s = statsMap[c.id] || { invoiceCount: 0, invoiceTotal: 0, todayCount: 0, todayTotal: 0 };
            return { ...c, ...s };
        });

        // Compute summary stats
        const stats = {
            totalContacts: this.state.allContacts.length,
            todayInvoices: 0,
            todayAmount: 0,
            totalInvoices: 0,
            totalAmount: 0,
        };
        for (const c of this.state.allContacts) {
            stats.todayInvoices += c.todayCount;
            stats.todayAmount += c.todayTotal;
            stats.totalInvoices += c.invoiceCount;
            stats.totalAmount += c.invoiceTotal;
        }
        this.state.summaryStats = stats;
    }

    back() {
        if (this.state.view === "block_detail") {
            this.state.view = "blocks";
            this.state.selectedBlock = null;
            this.state.allContacts = [];
            this.state.searchQuery = "";
        }
    }

    openContact(contact) {
        this.action.doAction({
            type: "ir.actions.act_window",
            name: contact.name,
            res_model: "res.partner",
            res_id: contact.id,
            view_mode: "form",
            views: [[false, "form"]],
            target: "current",
        });
    }

    formatAmount(value) {
        if (!value) return "0.00";
        return value.toLocaleString("en-BD", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    }
}

registry.category("actions").add("sd_customer_zones", CustomerZones);
