import frappe
from frappe.utils import nowdate


def generate_scheduled_visits():
    plans = frappe.get_all(
        "Preventive Maintenance",
        filters={
            "active": 1,
            "next_visit_date": ["<=", nowdate()]
        },
        fields=["name", "equipment", "assigned_technician", "frequency_days", "next_visit_date"]
    )

    for plan in plans:
        exists = frappe.db.exists(
            "Scheduled Maintenance Visit",
            {
                "maintenance_plan": plan.name,
                "scheduled_date": plan.next_visit_date
            }
        )
        if exists:
            continue

        visit = frappe.get_doc({
            "doctype": "Scheduled Maintenance Visit",
            "maintenance_plan": plan.name,
            "equipment": plan.equipment,
            "technician": plan.assigned_technician,
            "scheduled_date": plan.next_visit_date,
            "status": "Planned"
        })
        visit.insert(ignore_permissions=True)

        plan_doc = frappe.get_doc("Preventive Maintenance", plan.name)
        plan_doc.next_visit_date = frappe.utils.add_days(plan.next_visit_date, plan.frequency_days)
        plan_doc.save(ignore_permissions=True)