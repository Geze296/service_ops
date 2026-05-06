// Copyright (c) 2026, Geze29 and contributors
// For license information, please see license.txt

frappe.ui.form.on("Work Order", {
    refresh(frm) {
        if (!frm.is_new() && frm.doc.status === "Assigned") {
            frm.add_custom_button("Start Work", function () {
                frm.set_value("status", "In Progress");
                frm.set_value("actual_start", frappe.datetime.now_datetime());
                frm.save();
            });
        }

        if (!frm.is_new() && frm.doc.status === "In Progress") {
            frm.add_custom_button("Complete Work", function () {
                frm.set_value("status", "Completed");
                frm.set_value("actual_end", frappe.datetime.now_datetime());
                frm.save();
            });
        }
    },

    actual_end(frm) {
        if (frm.doc.actual_start && frm.doc.actual_end) {
            let hours = frappe.datetime.get_hour_diff(frm.doc.actual_end, frm.doc.actual_start);
            frm.set_value("labor_hours", hours);
        }
    }
});