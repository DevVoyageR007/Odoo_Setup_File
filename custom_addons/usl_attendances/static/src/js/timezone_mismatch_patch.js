/** @odoo-module **/
import { TimezoneMismatchField } from "@web/views/fields/timezone_mismatch/timezone_mismatch_field";

const originalMismatch = Object.getOwnPropertyDescriptor(
    TimezoneMismatchField.prototype, "mismatch"
);

// Override: suppress timezone mismatch warnings.
// In a multi-timezone deployment these warnings are noise — the server-side
// attendance engine calculates hours using the company's configured timezone,
// not the browser's, so browser timezone is irrelevant for attendance data.
Object.defineProperty(TimezoneMismatchField.prototype, "mismatch", {
    get() {
        return false;
    },
    configurable: true,
});
