# -*- coding: utf-8 -*-
# from odoo import http


# class SaleProductDimension(http.Controller):
#     @http.route('/sale_product_dimension/sale_product_dimension', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/sale_product_dimension/sale_product_dimension/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('sale_product_dimension.listing', {
#             'root': '/sale_product_dimension/sale_product_dimension',
#             'objects': http.request.env['sale_product_dimension.sale_product_dimension'].search([]),
#         })

#     @http.route('/sale_product_dimension/sale_product_dimension/objects/<model("sale_product_dimension.sale_product_dimension"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('sale_product_dimension.object', {
#             'object': obj
#         })

