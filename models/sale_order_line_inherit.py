from odoo import fields, models, api

class saleOrderLineInherit(models.Model):
    _inherit = 'sale.order.line'
    dimension = fields.Char(string='Dimension')

    @api.onchange('product_template_id')
    def _onchange_product_id(self):
        self.dimension = self.product_template_id.dimension

    def _prepare_procurement_values(self, group_id=False):
        values = super()._prepare_procurement_values(group_id)
        values['dimension'] = self.dimension
        return values

    def _prepare_invoice_line(self, **optional_values):
        res = super()._prepare_invoice_line(**optional_values)
        res['dimension'] = self.move_ids.dimension
        return res



class saleOrder(models.Model):
    _inherit = 'sale.order'

    def sale_order_xlsx_report(self):
        return {
            'type':'ir.actions.act_url',
            'url':f"/sale_order/reports/excel/{self.id}",
            'target': 'new'
        }