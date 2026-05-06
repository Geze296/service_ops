# Copyright (c) 2026, Geze29 and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class ScheduledMaintenance(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		equipment: DF.Link | None
		generated_on: DF.Datetime | None
		maintenance_plan: DF.Link | None
		scheduled_date: DF.Date | None
		status: DF.Literal["Planned", "Assigned", "Completed", "Skipped"]
		technician: DF.Link | None
	# end: auto-generated types

	pass
