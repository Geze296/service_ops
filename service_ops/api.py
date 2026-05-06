import frappe


@frappe.whitelist()
def get_ticket_defaults(equipment):
    equipment_doc = frappe.get_doc("Equipment", equipment)

    contract = frappe.db.get_value(
        "Service Contract",
        {"equipment": equipment, "status": "Active"},
        ["name", "sla_policy"],
        as_dict=True
    )

    response = {
        "customer": equipment_doc.customer,
        "customer_site": equipment_doc.customer_site,
    }

    if contract:
        response["service_contract"] = contract.name
        response["sla_policy"] = contract.sla_policy

    return response


@frappe.whitelist()
def create_work_order_from_ticket(ticket_name):
    ticket = frappe.get_doc("Service Ticket", ticket_name)

    work_order = frappe.get_doc({
        "doctype": "Work Order",
        "service_ticket": ticket.name,
        "status": "Assigned"
    })
    work_order.insert(ignore_permissions=True)

    ticket.status = "Assigned"
    ticket.save(ignore_permissions=True)

    return work_order.name


@frappe.whitelist()
def create_service_ticket(customer, title, priority="Medium", description=None):
    doc = frappe.get_doc({
        "doctype": "Service Ticket",
        "customer": customer,
        "title": title,
        "priority": priority,
        "description": description,
        "source_channel": "API"
    })
    doc.insert(ignore_permissions=True)
    return {"name": doc.name, "status": doc.status}


@frappe.whitelist()
def get_ticket_status(ticket_name):
    doc = frappe.get_doc("Service Ticket", ticket_name)
    return {
        "name": doc.name,
        "status": doc.status,
        "response_due_by": doc.response_due_by,
        "assigned_to": doc.assigned_to
    }