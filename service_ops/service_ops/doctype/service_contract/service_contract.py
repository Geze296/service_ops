# Copyright (c) 2026, Geze29 and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class ServiceContract(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		contract_value: DF.Currency
		customer: DF.Link
		customer_site: DF.Link | None
		end_date: DF.Date
		equipment: DF.Link | None
		sla_policy: DF.Link | None
		start_date: DF.Date
		status: DF.Literal["Draft", "Active", "Expired"]
	# end: auto-generated types

	pass
