# Copyright (c) 2026, Geze29 and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class PreventiveMaintenance(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		active: DF.Check
		assigned_technician: DF.Link | None
		equipment: DF.Link
		frequency_days: DF.Int
		next_visit_date: DF.Date
	# end: auto-generated types

	pass
