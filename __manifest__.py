# -*- coding: utf-8 -*-
##############################################################################
#
#    Odoo, Open Source Management Solution
#    Copyright (C) Wan Buffer Services (<https://wanbuffer.com/>).
#
#    For Module Support : support@wanbuffer.com
#
##############################################################################

{
    "name": "Product Multi Sale Order",
    "author": "Wan Buffer Services",
    "maintainer": "Wan Buffer Services",
    "website": "https://wanbuffer.com",
    "support": "support@wanbuffer.com",
    "license": "OPL-1",

    "version": "18.0.1.0.0",

    "category": "Sales/Sales",

    "summary": """
    Add multiple products quickly to a Sale Order using a simple wizard.
    """,

    "description": """
Product Multi Sale Order
========================

This module allows users to easily add multiple products to a Sale Order
using a simple wizard interface.

Main Features
-------------

• Add products to an existing quotation from a wizard  
• Create sale order if it does not exist  
• Select multiple products at once  
• Automatically create sale order lines  
• Simple and user-friendly interface  

Usage
-----

1. Open a Sale Order.
2. Click on **Add Products** button.
3. Select the products and quantity.
4. Click **Add Product**.
5. The selected products will be added to the quotation.

Benefits
--------

• Faster product entry  
• Better usability for sales teams  
• Reduced manual work  

Compatible with Odoo 18.
    """,

    "depends": [
        "sale",
        "product",
    ],

    "data": [
        "security/ir.model.access.csv",
        "views/wizard_view.xml",
        "views/product_action.xml",
        "views/views.xml",
    ],

    "demo": [],
    "qweb": [],

    # App settings
    "installable": True,
    "application": True,
    "auto_install": False,
    "bootstrap": False,

    # Marketplace details
    "images": ["static/description/banner.png"],
    "price": 0,
    "currency": "EUR",

    # Development status
    "development_status": "Production/Stable",
    "technical_name": "product_multi_sale_order",
}