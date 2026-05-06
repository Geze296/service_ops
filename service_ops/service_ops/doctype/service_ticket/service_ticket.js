// Copyright (c) 2026, Geze29 and contributors
// For license information, please see license.txt

frappe.ui.form.on("Service Ticket", {
    setup(frm) {
        frm.set_query("customer_site", function () {
            return {
                filters: {
                    customer: frm.doc.customer
                }
            };
        });

        frm.set_query("equipment", function () {
            return {
                filters: {
                    customer: frm.doc.customer
                }
            };
        });
    },

    refresh(frm) {
        if (!frm.is_new() && frm.doc.status !== "Closed") {
            frm.add_custom_button("Create Work Order", function () {
                frappe.call({
                    method: "service_ops.api.create_work_order_from_ticket",
                    args: {
                        ticket_name: frm.doc.name
                    },
                    callback: function (r) {
                        if (r.message) {
                            frappe.set_route("Form", "Work Order", r.message);
                        }
                    }
                });
            });
        }
    },

    customer(frm) {
        frm.set_value("customer_site", null);
        frm.set_value("equipment", null);
    },

    equipment(frm) {
        if (!frm.doc.equipment) return;

        frappe.call({
            method: "service_ops.api.get_ticket_defaults",
            args: {
                equipment: frm.doc.equipment
            },
            callback: function (r) {
                if (r.message) {
                    frm.set_value(r.message);
                }
            }
        });
    },

    priority(frm) {
        if (frm.doc.priority === "Critical") {
            frappe.show_alert({
                message: "Critical ticket: dispatch quickly.",
                indicator: "red"
            });
        }
    }
});