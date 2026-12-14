# -*- coding: utf-8 -*-
{
    'name': 'Home Menu Icon Pack',
    'version': '19.0.1.0.0',
    'category': 'Extra Tools',
    'summary': 'One consistent flat icon set for 60+ Odoo apps on the Home menu, applied automatically on install',
    'description': """
Home Menu Icon Pack
===================
Replaces the Home menu icons of installed apps with one consistent,
modern icon set. Depends only on base: apps that are not installed are
skipped and every icon is re-applied on install and on upgrade.
    """,
    'author': 'CPA Books ERP',
    'website': 'https://cpabookserp.com',
    'live_test_url': 'https://cpabookserp.com/contactus',
    'support': 'info.cpabooks@gmail.com',
    'license': 'LGPL-3',
    'price': 0.00,
    'currency': 'USD',
    'depends': ['base'],
    'data': ['data/apply_icons.xml'],
    'images': ['static/description/banner.png'],
    'installable': True,
    'application': False,
    'auto_install': False,
    'post_init_hook': 'post_init_hook',
}
