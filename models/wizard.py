from odoo import models, fields


class MultiProductWizard(models.TransientModel):
    _name = 'multi.product.wizard'
    _description = 'Multi Product Wizard'

    partner_id = fields.Many2one(
        'res.partner',
        string="Customer",
        required=True
    )

    product_ids = fields.Many2many(
        'product.product',
        string="Products"
    )

    quantity = fields.Float(
        string="Quantity",
        default=1
    )

    def action_create_sale_order(self):

        order = False

        # If opened from quotation
        if self.env.context.get('active_model') == 'sale.order':
            order = self.env['sale.order'].browse(self.env.context.get('active_id'))

        # Otherwise create new order
        if not order:
            order = self.env['sale.order'].create({
                'partner_id': self.partner_id.id
            })

        for product in self.product_ids:
            self.env['sale.order.line'].create({
                'order_id': order.id,
                'product_id': product.id,
                'product_uom_qty': self.quantity,
                'price_unit': product.lst_price,
                'name': product.name
            })

        return {
            'type': 'ir.actions.act_window',
            'res_model': 'sale.order',
            'res_id': order.id,
            'view_mode': 'form',
            'target': 'current',
        }