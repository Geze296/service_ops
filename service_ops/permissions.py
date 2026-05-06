import frappe


def service_ticket_query(user):
    roles = frappe.get_roles(user)

    if "System Manager" in roles or "Service Manager" in roles or "Dispatcher" in roles:
        return ""

    if "Technician" in roles:
        return f"`tabService Ticket`.`assigned_to` = {frappe.db.escape(user)}"

    if "Customer Portal User" in roles:
        return f"`tabService Ticket`.`raised_by` = {frappe.db.escape(user)}"

    return "1=0"


def work_order_query(user):
    roles = frappe.get_roles(user)

    if "System Manager" in roles or "Service Manager" in roles or "Dispatcher" in roles:
        return ""

    if "Technician" in roles:
        return f"`tabWork Order`.`technician_user` = {frappe.db.escape(user)}"

    return "1=0"