# Copyright (c) 2026, Geze29 and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class WorkOrder(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF
		from service_ops.service_ops.doctype.parts_used.parts_used import PartsUsed
		from service_ops.service_ops.doctype.work_order_checklist.work_order_checklist import WorkOrderChecklist

		actual_end: DF.Datetime | None
		checklist: DF.Table[WorkOrderChecklist]
		follow_up_required: DF.Check
		labor_hours: DF.Float
		parts_used: DF.Table[PartsUsed]
		scheduled_end: DF.Datetime | None
		scheduled_start: DF.Datetime | None
		service_ticket: DF.Link
		status: DF.Literal["Draft", "Assigned", "In Progress", "Completed", "Closed"]
		technician: DF.Link | None
		technician_user: DF.Link | None
		total_parts_cost: DF.Currency
		visit_summary: DF.SmallText | None
	# end: auto-generated types

	pass
