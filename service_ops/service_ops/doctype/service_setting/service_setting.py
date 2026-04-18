# Copyright (c) 2026, Geze29 and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class ServiceSetting(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		auto_create_follow_up: DF.Check
		default_resolution_hours: DF.Int
		default_response_hours: DF.Int
		dispatch_email: DF.Data | None
	# end: auto-generated types

	pass
