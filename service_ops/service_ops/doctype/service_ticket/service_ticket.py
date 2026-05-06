# Copyright (c) 2026, Geze29 and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.model.naming import make_autoname
from frappe.utils import add_to_date, now_datetime

class ServiceTicket(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		assigned_to: DF.Link | None
		customer: DF.Link
		customer_site: DF.Link | None
		description: DF.SmallText | None
		equipment: DF.Link | None
		escalation_level: DF.Int
		issue_type: DF.Data | None
		priority: DF.Literal["Low", "Medium", "High", "Critical"]
		raised_by: DF.Link | None
		reported_on: DF.Datetime | None
		resolution_notes: DF.SmallText | None
		response_due_by: DF.Datetime | None
		service_contract: DF.Link | None
		sla_policy: DF.Link | None
		source_channel: DF.Literal["Phone", "Email", "Portal", "WhatsApp"]
		status: DF.Literal["Draft", "Open", "Assigned", "In Progress", "Waiting for Parts", "Waiting for Customer\\nCompleted\\nApproved\\nBilled\\nClosed"]
		title: DF.Data
	# end: auto-generated types

	def autoname(self):
		self.name = make_autoname("ST-.YYYY.#####")
	
	def before_insert(self):
		if not self.reported_on:
			self.reported_on = now_datetime()
		if not self.raised_by:
			self.raised_by = frappe.session.user
	def validate(self):
		self.set_default_status()
		self.validate_customer_site()
		self.pull_contract_and_sla()
		self.set_response_due_by()
		self.set_escalation_level()

	def after_insert(self):
		frappe.enqueue(
			"service_ops.jobs.sla.send_new_ticket_alert",
			queue="short",
			ticket_name=self.name
		)

	def set_default_status(self):
		if not self.status:
			self.status = "Open"

	def validate_customer_site(self):
		if self.customer and self.customer_site:
			linked_customer = frappe.db.get_value(
				"Customer Site",
				self.customer_site,
				"customer"
			)
			if linked_customer and linked_customer != self.customer:
				frappe.throw("Selected Customer Site does not belong to this Customer.")
	
	def pull_contract_and_sla(self):
		if self.equipment and not self.service_contract:
			active_contract = frappe.db.get_value(
				"Service Contract",
				{
					"equipment": self.equipment,
					"status": "Active"
				},
				"name"
			)
			if active_contract:
				self.service_contract = active_contract

		if self.service_contract and not self.sla_policy:
			self.sla_policy = frappe.db.get_value(
				"Service Contract",
				self.service_contract,
				"sla_policy"
			)

	def set_response_due_by(self):
		if self.sla_policy:
			hours = frappe.db.get_value("SLA Policy", self.sla_policy, "response_hours") or 0
		else:
			hours = frappe.db.get_single_value("Service Settings", "default_response_hours") or 0

		if hours:
			base_dt = self.reported_on or now_datetime()
			self.response_due_by = add_to_date(base_dt, hours=hours, as_datetime=True)

	def set_escalation_level(self):
		mapping = {
			"Low": 0,
			"Medium": 0,
			"High": 1,
			"Critical": 2,
		}
		self.escalation_level = mapping.get(self.priority, 0)