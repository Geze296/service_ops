# Copyright (c) 2026, Geze29 and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class WorkOrderChecklist(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		is_done: DF.Check
		parent: DF.Data
		parentfield: DF.Data
		parenttype: DF.Data
		task: DF.Data | None
	# end: auto-generated types

	pass
