# Copyright (c) 2026, Geze29 and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class CustomerSite(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		address_line_1: DF.Data | None
		city: DF.Data | None
		contact_person: DF.Data | None
		contact_phone: DF.Data | None
		country: DF.Data | None
		customer: DF.Link
		site_name: DF.Data
	# end: auto-generated types

	pass
