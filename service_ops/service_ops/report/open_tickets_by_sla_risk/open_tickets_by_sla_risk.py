import frappe
from frappe.utils import now_datetime, time_diff_in_hours


def execute(filters=None):
    columns = [
        {"label": "Ticket", "fieldname": "name", "fieldtype": "Link", "options": "Service Ticket", "width": 160},
        {"label": "Customer", "fieldname": "customer", "fieldtype": "Link", "options": "Customer", "width": 180},
        {"label": "Priority", "fieldname": "priority", "fieldtype": "Data", "width": 100},
        {"label": "Status", "fieldname": "status", "fieldtype": "Data", "width": 120},
        {"label": "Response Due By", "fieldname": "response_due_by", "fieldtype": "Datetime", "width": 180},
        {"label": "Hours Left", "fieldname": "hours_left", "fieldtype": "Float", "width": 100},
        {"label": "Risk", "fieldname": "risk", "fieldtype": "Data", "width": 100},
    ]

    records = frappe.get_all(
        "Service Ticket",
        filters={"status": ["not in", ["Closed", "Completed"]]},
        fields=["name", "customer", "priority", "status", "response_due_by"],
        order_by="response_due_by asc"
    )

    now = now_datetime()
    data = []

    for row in records:
        hours_left = None
        risk = "Normal"

        if row.response_due_by:
            hours_left = round(time_diff_in_hours(row.response_due_by, now), 2)
            if hours_left < 0:
                risk = "Breached"
            elif hours_left <= 2:
                risk = "Critical"
            elif hours_left <= 8:
                risk = "Warning"

        data.append({
            **row,
            "hours_left": hours_left,
            "risk": risk
        })

    return columns, data