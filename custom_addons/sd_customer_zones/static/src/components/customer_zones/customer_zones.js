/** @odoo-module **/

import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class CustomerZones extends Component {
    static template = "sd_customer_zones.CustomerZones";
    static props = {};

    // Professional dark accent palette (12 colors)
    static ZONE_COLORS = [
        '#34495e', '#c0392b', '#d35400', '#f39c12', '#2980b9',
        '#8e44ad', '#e67e22', '#16a085', '#2c3e8c', '#9b59b6',
        '#27ae60', '#6c5ce7',
    ];

    setup() {
        this.orm = useService("orm");
        this.action = useService("action");

        this.state = useState({
            view: "zones",
            zones: [],
            selectedZone: null,
            selectedBlockArea: null,
            blockAreas: [],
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
            await this.loadZones();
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

    getZoneAccentColor(colorIndex) {
        return CustomerZones.ZONE_COLORS[colorIndex] || CustomerZones.ZONE_COLORS[0];
    }

    onSearchInput(ev) {
        this.state.searchQuery = ev.target.value;
    }

    async loadZones() {
        this.state.loading = true;
        try {
            this.state.zones = await this.orm.searchRead(
                "sd.zone",
                [["active", "=", true]],
                ["name", "code", "color", "partner_count", "block_area_count"],
                { order: "name" },
            );

            // Load invoice stats per zone
            if (this.state.zones.length > 0) {
                const zoneIds = this.state.zones.map(z => z.id);

                // Get all active partners grouped by zone
                const partners = await this.orm.searchRead(
                    "res.partner",
                    [["zone_id", "in", zoneIds]],
                    ["id", "zone_id"],
                    { limit: 5000 },
                );

                // Map partnerId -> zoneId
                const partnerZoneMap = {};
                const partnersByZone = {};
                for (const p of partners) {
                    const zid = p.zone_id[0];
                    partnerZoneMap[p.id] = zid;
                    if (!partnersByZone[zid]) partnersByZone[zid] = [];
                    partnersByZone[zid].push(p.id);
                }

                const allPartnerIds = Object.keys(partnerZoneMap).map(Number);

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

                    // Build zone invoice stats
                    const zoneInvoiceMap = {};
                    for (const zid of zoneIds) {
                        zoneInvoiceMap[zid] = { invoiceCount: 0, invoiceTotal: 0, todayCount: 0, todayTotal: 0 };
                    }
                    for (const inv of allInvoices) {
                        const pid = inv.partner_id[0];
                        const zid = partnerZoneMap[pid];
                        if (zid && zoneInvoiceMap[zid]) {
                            zoneInvoiceMap[zid].invoiceCount += 1;
                            zoneInvoiceMap[zid].invoiceTotal += inv.amount_total_signed;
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
                        const zid = partnerZoneMap[pid];
                        if (zid && zoneInvoiceMap[zid]) {
                            zoneInvoiceMap[zid].todayCount += 1;
                            zoneInvoiceMap[zid].todayTotal += inv.amount_total_signed;
                        }
                    }

                    // Merge invoice stats into zone objects
                    this.state.zones = this.state.zones.map(z => ({
                        ...z,
                        ...zoneInvoiceMap[z.id],
                    }));
                }
            }
        } catch (e) {
            console.error("Failed to load zones:", e);
        }
        this.state.loading = false;
    }

    async selectZone(zone) {
        this.state.loading = true;
        this.state.selectedZone = zone;
        this.state.selectedBlockArea = null;
        this.state.searchQuery = "";
        this.state.allContacts = [];
        this.state.view = "zone_detail";

        try {
            this.state.blockAreas = await this.orm.searchRead(
                "sd.block.area",
                [["zone_id", "=", zone.id], ["active", "=", true]],
                ["name", "code", "partner_count"],
                { order: "name" },
            );
            await this._loadContacts([["zone_id", "=", zone.id]]);
        } catch (e) {
            console.error("Failed to load zone detail:", e);
        }
        this.state.loading = false;
    }

    async selectBlockArea(blockArea) {
        this.state.selectedBlockArea = blockArea;
        this.state.loading = true;
        try {
            await this._loadContacts([["block_area_id", "=", blockArea.id]]);
        } catch (e) {
            console.error("Failed to load block area contacts:", e);
        }
        this.state.loading = false;
    }

    async clearBlockAreaFilter() {
        this.state.selectedBlockArea = null;
        this.state.loading = true;
        try {
            await this._loadContacts([
                ["zone_id", "=", this.state.selectedZone.id],
            ]);
        } catch (e) {
            console.error("Failed to load contacts:", e);
        }
        this.state.loading = false;
    }

    async _loadContacts(domain) {
        const contacts = await this.orm.searchRead(
            "res.partner",
            domain,
            ["name", "phone", "email", "block_area_id", "zone_id", "is_company"],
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
        if (this.state.view === "zone_detail") {
            this.state.view = "zones";
            this.state.selectedZone = null;
            this.state.selectedBlockArea = null;
            this.state.allContacts = [];
            this.state.blockAreas = [];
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
