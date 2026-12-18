/** @odoo-module **/
/* Drag-and-Drop Report Builder UI — usl_bi */

import { registry } from "@web/core/registry";
import { standardFieldProps } from "@web/views/fields/standard_field_props";
import { Component, useState, useRef } from "@odoo/owl";

/**
 * Drag-and-Drop Report Builder Widget
 *
 * Replaces the manual JSON text entry with a visual drag-and-drop interface
 * where users drag fields into the report, reorder them, and configure filters.
 */
export class ReportBuilderDnD extends Component {
    static template = "usl_bi.ReportBuilderDnD";
    static props = { ...standardFieldProps };

    setup() {
        this.state = useState({
            availableFields: [],
            selectedFields: [],
            filters: [],
            groupBy: [],
            sortBy: [],
            dragSource: null,
            dragOverTarget: null,
        });
        this.rootRef = useRef("root");
    }

    getAvailableFields() {
        const model = this.props.record.data.query_model;
        if (!model) return [];
        // In production, this would introspect the model's _fields
        return [
            { name: "id", type: "integer", label: "ID" },
            { name: "name", type: "char", label: "Name" },
            { name: "create_date", type: "datetime", label: "Created" },
            { name: "state", type: "selection", label: "Status" },
            { name: "amount_total", type: "monetary", label: "Total Amount" },
            { name: "partner_id", type: "many2one", label: "Partner" },
            { name: "user_id", type: "many2one", label: "User" },
            { name: "company_id", type: "many2one", label: "Company" },
        ];
    }

    onDragStart(ev, field) {
        this.state.dragSource = field;
        ev.dataTransfer.effectAllowed = "copy";
        ev.dataTransfer.setData("text/plain", field.name);
    }

    onDragOver(ev, target) {
        ev.preventDefault();
        ev.dataTransfer.dropEffect = "copy";
        this.state.dragOverTarget = target;
    }

    onDrop(ev, targetList) {
        ev.preventDefault();
        const fieldName = ev.dataTransfer.getData("text/plain");
        const field = this.state.availableFields.find((f) => f.name === fieldName);
        if (field && !this.state.selectedFields.find((f) => f.name === fieldName)) {
            this.state.selectedFields.push({ ...field, aggregation: "none", alias: field.label });
        }
        this.state.dragSource = null;
        this.state.dragOverTarget = null;
    }

    removeField(index) {
        this.state.selectedFields.splice(index, 1);
    }

    moveField(fromIndex, toIndex) {
        const [moved] = this.state.selectedFields.splice(fromIndex, 1);
        this.state.selectedFields.splice(toIndex, 0, moved);
    }

    addFilter() {
        this.state.filters.push({ field: "", operator: "=", value: "" });
    }

    removeFilter(index) {
        this.state.filters.splice(index, 1);
    }

    exportToJson() {
        return JSON.stringify({
            fields: this.state.selectedFields,
            filters: this.state.filters,
            group_by: this.state.groupBy,
            sort_by: this.state.sortBy,
        });
    }
}

export const reportBuilderDnD = {
    component: ReportBuilderDnD,
    supportedTypes: ["json"],
};

registry.category("fields").add("report_builder_dnd", reportBuilderDnD);
