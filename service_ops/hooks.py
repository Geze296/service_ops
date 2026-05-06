app_name = "service_ops"
app_title = "Service Ops"
app_publisher = "Geze29"
app_description = "Field Service and Preventive maintenance"
app_email = "gezahegngulilat1@gmail.com"
app_license = "mit"




scheduler_events = {
    "hourly": [
        "service_ops.jobs.sla.process_sla_breaches"
    ],
    "daily": [
        "service_ops.jobs.maintenance.generate_scheduled_visits",
        "service_ops.jobs.digest.send_manager_digest"
    ]
}

permission_query_conditions = {
    "Service Ticket": "service_ops.permissions.service_ticket_query",
    "Work Order": "service_ops.permissions.work_order_query"
}

fixtures = [
    "Workflow",
    "Role",
    "Web Form",
    "Report"
]

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "service_ops",
# 		"logo": "/assets/service_ops/logo.png",
# 		"title": "Service Ops",
# 		"route": "/service_ops",
# 		"has_permission": "service_ops.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/service_ops/css/service_ops.css"
# app_include_js = "/assets/service_ops/js/service_ops.js"

# include js, css files in header of web template
# web_include_css = "/assets/service_ops/css/service_ops.css"
# web_include_js = "/assets/service_ops/js/service_ops.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "service_ops/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "service_ops/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "service_ops.utils.jinja_methods",
# 	"filters": "service_ops.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "service_ops.install.before_install"
# after_install = "service_ops.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "service_ops.uninstall.before_uninstall"
# after_uninstall = "service_ops.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "service_ops.utils.before_app_install"
# after_app_install = "service_ops.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "service_ops.utils.before_app_uninstall"
# after_app_uninstall = "service_ops.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "service_ops.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "service_ops.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"service_ops.tasks.all"
# 	],
# 	"daily": [
# 		"service_ops.tasks.daily"
# 	],
# 	"hourly": [
# 		"service_ops.tasks.hourly"
# 	],
# 	"weekly": [
# 		"service_ops.tasks.weekly"
# 	],
# 	"monthly": [
# 		"service_ops.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "service_ops.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "service_ops.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "service_ops.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "service_ops.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["service_ops.utils.before_request"]
# after_request = ["service_ops.utils.after_request"]

# Job Events
# ----------
# before_job = ["service_ops.utils.before_job"]
# after_job = ["service_ops.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"service_ops.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
export_python_type_annotations = True

# Require all whitelisted methods to have type annotations
require_type_annotated_api_methods = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

