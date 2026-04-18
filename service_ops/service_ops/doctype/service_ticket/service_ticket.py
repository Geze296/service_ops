# Copyright (c) 2026, Geze29 and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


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

	pass
