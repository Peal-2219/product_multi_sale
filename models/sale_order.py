from odoo import models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    def action_open_product_wizard(self):

        return {
            'type': 'ir.actions.act_window',
            'name': 'Add Products',
            'res_model': 'multi.product.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'active_model': 'sale.order',
                'active_id': self.id,
                'default_partner_id': self.partner_id.id
            }
        }