# Copyright (c) 2026, Geze29 and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class SLAPolicy(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		active: DF.Check
		policy_name: DF.Data
		priority_level: DF.Literal["Low", "Medium", "High", "Critical"]
		resolution_hours: DF.Float
		response_hours: DF.Float
	# end: auto-generated types

	pass
