{
    'name': 'Labour Timesheet Manager',
    'summary': 'Monthly timesheet sheet by client project and by labour supplier: type hours like in Excel, attendance status, project-wise Excel and print, WhatsApp picture',
    'version': '14.0.1.0.0',
    'category': 'Operations/Timesheets',
    'author': 'CPA Books ERP',
    'website': 'https://cpabookserp.com',
    'live_test_url': 'https://cpabookserp.com/contactus',
    'support': 'info.cpabooks@gmail.com',
    'license': 'LGPL-3',
    'price': 0.00,
    'currency': 'USD',
    'description': """
Project or labour supplier > employee > days of a month or week.
Hours are typed in the sheet; Excel, print and WhatsApp picture use the same data.
Needs only standard Odoo apps.
""",
    'depends': ['web', 'hr', 'project', 'hr_timesheet'],
    'external_dependencies': {'python': ['openpyxl']},
    'data': [
        'security/ir.model.access.csv',
        'views/assets.xml',
        'views/hr_employee_views.xml',
        'views/timesheet_print_templates.xml',
        'views/timesheet_views.xml',
    ],
    'qweb': ['static/src/xml/timesheet_grid.xml'],
    'images': ['static/description/banner.png'],
    'installable': True,
    'application': True,
}
