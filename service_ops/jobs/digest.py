import frappe


def send_manager_digest():
    open_tickets = frappe.db.count(
        "Service Ticket",
        {"status": ["not in", ["Closed", "Completed"]]}
    )
    open_work_orders = frappe.db.count(
        "Work Order",
        {"status": ["not in", ["Closed", "Completed"]]}
    )

    frappe.logger().info(
        f"Daily digest - Open Tickets: {open_tickets}, Open Work Orders: {open_work_orders}"
    )


def enqueue_completed_work_order_pdf(work_order_name):
    frappe.logger().info(f"Generate/send PDF for completed work order: {work_order_name}")