# Copyright (c) 2026, Geze29 and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Equipment(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		customer: DF.Link
		customer_site: DF.Link
		equipment_name: DF.Data
		equipment_type: DF.Data | None
		installation_date: DF.Date | None
		required_skill: DF.Data | None
		serial_no: DF.Data | None
		status: DF.Literal["Active", "Inactive", "Under Maintenance"]
		warranty_end_date: DF.Date | None
	# end: auto-generated types

	pass
