from odoo import models, fields

class RetailOrder(models.Model):
    _name = 'retail.order'
    _description = 'Transaksi Retail'

    name = fields.Char('No. Order', required=True)
    customer_id = fields.Many2one('retail.customer', string='Pelanggan')
    line_ids = fields.One2many('retail.order.line', 'order_id', string='Item')

class RetailOrderLine(models.Model):
    _name = 'retail.order.line'
    _description = 'Item Transaksi'

    order_id = fields.Many2one('retail.order', string='Transaksi', required=True, ondelete='cascade')
    product_id = fields.Many2one('retail.product', string='Produk')
    qty = fields.Integer('Jumlah', default=1)
    price_unit = fields.Float('Harga Satuan')