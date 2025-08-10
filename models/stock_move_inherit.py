from odoo import fields, models, api
import logging
_logger = logging.getLogger(__name__)
class StockMoveInherit(models.Model):
    _inherit = 'stock.move'
    dimension = fields.Char(string='Dimension',store=True, readonly=False)

