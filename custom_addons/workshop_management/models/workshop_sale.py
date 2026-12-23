from odoo import api, fields, models
from odoo.exceptions import UserError


class WorkshopSale(models.Model):
    _name = 'workshop.sale'
    _description = 'Cashier Transaction'
    _order = 'id desc'

    name = fields.Char(string='Number', default='New', readonly=True, copy=False)
    customer_id = fields.Many2one('workshop.customer', required=True)
    date = fields.Datetime(default=fields.Datetime.now, required=True)
    line_ids = fields.One2many('workshop.sale.line', 'sale_id', string='Items', copy=True)
    total = fields.Float(compute='_compute_total', store=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('paid', 'Paid'),
        ('cancel', 'Cancelled'),
    ], default='draft', readonly=True, copy=False)

    @api.depends('line_ids.subtotal')
    def _compute_total(self):
        for sale in self:
            sale.total = sum(sale.line_ids.mapped('subtotal'))

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            vals['name'] = self.env['ir.sequence'].next_by_code('workshop.sale') or 'New'
        return super().create(vals_list)

    def action_pay(self):
        for sale in self.filtered(lambda s: s.state == 'draft'):
            if not sale.line_ids:
                raise UserError('Add at least one item.')
            for line in sale.line_ids:
                if line.quantity <= 0:
                    raise UserError('Quantity must be greater than zero.')
                product = line.product_id
                if product.category != 'service':
                    if product.stock < line.quantity:
                        raise UserError('Not enough stock for %s.' % product.name)
                    product.stock -= line.quantity
            sale.state = 'paid'

    def action_cancel(self):
        self.filtered(lambda s: s.state == 'draft').state = 'cancel'


class WorkshopSaleLine(models.Model):
    _name = 'workshop.sale.line'
    _description = 'Cashier Transaction Line'

    sale_id = fields.Many2one('workshop.sale', required=True, ondelete='cascade')
    product_id = fields.Many2one('workshop.product', string='Item', required=True)
    quantity = fields.Integer(default=1, required=True)
    price = fields.Float(compute='_compute_price', store=True, readonly=False)
    subtotal = fields.Float(compute='_compute_subtotal', store=True)

    @api.depends('product_id')
    def _compute_price(self):
        for line in self:
            line.price = line.product_id.price

    @api.depends('quantity', 'price')
    def _compute_subtotal(self):
        for line in self:
            line.subtotal = line.quantity * line.price