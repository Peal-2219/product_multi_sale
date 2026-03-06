# -*- coding: utf-8 -*-
# from odoo import http


# class ProductMultiSale(http.Controller):
#     @http.route('/product_multi_sale/product_multi_sale', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/product_multi_sale/product_multi_sale/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('product_multi_sale.listing', {
#             'root': '/product_multi_sale/product_multi_sale',
#             'objects': http.request.env['product_multi_sale.product_multi_sale'].search([]),
#         })

#     @http.route('/product_multi_sale/product_multi_sale/objects/<model("product_multi_sale.product_multi_sale"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('product_multi_sale.object', {
#             'object': obj
#         })

