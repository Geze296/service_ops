# Copyright (c) 2026, Geze29 and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Technician(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF
		from service_ops.service_ops.doctype.technician_skill.technician_skill import TechnicianSkill

		active: DF.Check
		phone: DF.Data | None
		skills: DF.Table[TechnicianSkill]
		technician_name: DF.Data
		user_id: DF.Link | None
	# end: auto-generated types

	pass
