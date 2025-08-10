from odoo import fields, models,api

class productTemplateInherit(models.Model):
    _inherit = 'product.template'
    dimension = fields.Char(string='Dimension')

