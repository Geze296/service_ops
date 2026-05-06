# Copyright (c) 2026, Geze29 and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import time_diff_in_hours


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

	def validate(self):
		self.set_technician_user()
		self.validate_technician_skill()
		self.compute_parts_cost()
		self.compute_labor_hours()
		self.validate_close_rules()
		self.compute_child_amounts()

	def on_update(self):
		if self.status == "Completed":
			frappe.enqueue(
				"service_ops.jobs.digest.enqueue_completed_work_order_pdf",
				queue="short",
				work_order_name=self.name
			)

	def set_technician_user(self):
		if self.technician:
			self.technician_user = frappe.db.get_value(
				"Technician",
				self.technician,
				"user_id"
			)

	def validate_technician_skill(self):
		if not self.technician or not self.service_ticket:
			return

		equipment = frappe.db.get_value(
			"Service Ticket",
			self.service_ticket,
			"equipment"
		)
		if not equipment:
			return

		required_skill = frappe.db.get_value(
			"Equipment",
			equipment,
			"required_skill"
		)
		if not required_skill:
			return

		skills = frappe.get_all(
			"Technician Skill",
			filters={"parent": self.technician},
			pluck="skill"
		)

		if required_skill not in skills:
			frappe.throw(
				f"Technician does not have required skill: {required_skill}"
			)

	def compute_child_amounts(self):
		for row in self.parts_used:
			row.amount = (row.qty or 0) * (row.rate or 0)

	def compute_parts_cost(self):
		self.total_parts_cost = sum((row.qty or 0) * (row.rate or 0) for row in self.parts_used)

	def compute_labor_hours(self):
		if self.actual_start and self.actual_end:
			self.labor_hours = round(
				time_diff_in_hours(self.actual_end, self.actual_start), 2
			)

	def validate_close_rules(self):
		if self.status in ("Completed", "Closed"):
			incomplete = [row.task for row in self.checklist if not row.is_done]
			if incomplete:
				frappe.throw(
					"Cannot complete Work Order. Incomplete checklist tasks: "
					+ ", ".join(incomplete)
				)

			if not self.visit_summary:
				frappe.throw("Visit Summary is required before completion.")