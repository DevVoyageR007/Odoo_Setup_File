/** @odoo-module **/

import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class CustomerZones extends Component {
    static template = "sd_customer_zones.CustomerZones";
    static props = {};

    setup() {
        this.orm = useService("orm");
        this.action = useService("action");

        this.state = useState({
            view: "zones",
            zones: [],
            selectedZone: null,
            selectedBlockArea: null,
            blockAreas: [],
            contacts: [],
            loading: true,
        });

        onWillStart(async () => {
            await this.loadZones();
        });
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
        } catch (e) {
            console.error("Failed to load zones:", e);
        }
        this.state.loading = false;
    }

    async selectZone(zone) {
        this.state.loading = true;
        this.state.selectedZone = zone;
        this.state.selectedBlockArea = null;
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
            this.state.contacts = [];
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
        this.state.contacts = contacts.map(c => {
            const s = statsMap[c.id] || { invoiceCount: 0, invoiceTotal: 0, todayCount: 0, todayTotal: 0 };
            return { ...c, ...s };
        });
    }

    back() {
        if (this.state.view === "zone_detail") {
            this.state.view = "zones";
            this.state.selectedZone = null;
            this.state.selectedBlockArea = null;
            this.state.contacts = [];
            this.state.blockAreas = [];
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

    getCardBgClass(colorIndex) {
        const bgs = [
            "bg-light", "bg-primary", "bg-success", "bg-warning",
            "bg-danger", "bg-info", "bg-light", "bg-dark",
            "bg-light", "bg-light", "bg-secondary", "bg-light",
        ];
        return bgs[colorIndex] || "bg-light";
    }

    getTextClass(colorIndex) {
        const texts = [
            "", "text-white", "text-white", "text-dark",
            "text-white", "text-white", "", "text-white",
            "", "", "text-white", "",
        ];
        return texts[colorIndex] || "";
    }
}

registry.category("actions").add("sd_customer_zones", CustomerZones);
