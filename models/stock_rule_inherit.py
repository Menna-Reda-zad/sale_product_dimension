from odoo import models
import logging
_logger = logging.getLogger(__name__)

class StockRuleInherit(models.Model):
    _inherit = 'stock.rule'

    def _get_custom_move_fields(self):
        fields = super(StockRuleInherit, self)._get_custom_move_fields()
        fields += ['dimension']
        return fields