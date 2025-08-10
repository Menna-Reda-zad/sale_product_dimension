from odoo import fields, models, api

class AccountMoveLineInherit(models.Model):
    _inherit = 'account.move.line'
    dimension = fields.Char(string='Dimension',readonly=True)


