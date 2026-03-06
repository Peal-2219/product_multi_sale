from odoo import models

class ProductProduct(models.Model):
    _inherit = "product.product"

    def action_open_product_wizard(self):

        return {
            'type': 'ir.actions.act_window',
            'name': 'Create Sale Order',
            'res_model': 'multi.product.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_product_ids': [(6, 0, self.ids)]
            }
        }