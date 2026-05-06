import frappe
from frappe.utils import now_datetime


def send_new_ticket_alert(ticket_name):
    frappe.logger().info(f"New Service Ticket created: {ticket_name}")


def process_sla_breaches():
    tickets = frappe.get_all(
        "Service Ticket",
        filters={
            "status": ["not in", ["Closed", "Completed"]],
            "response_due_by": ["<", now_datetime()]
        },
        fields=["name", "priority", "assigned_to"]
    )

    for ticket in tickets:
        doc = frappe.get_doc("Service Ticket", ticket.name)
        doc.escalation_level = max((doc.escalation_level or 0), 1)
        doc.save(ignore_permissions=True)