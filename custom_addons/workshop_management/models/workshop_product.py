from odoo import fields, models


class WorkshopProduct(models.Model):
    _name = 'workshop.product'
    _description = 'Spare Part'
    _order = 'name'

    code = fields.Char(required=True)
    name = fields.Char(required=True)
    category = fields.Selection([
        ('sparepart', 'Spare Part'),
        ('oil', 'Oil'),
        ('service', 'Service'),
    ], required=True, default='sparepart')
    price = fields.Float()
    stock = fields.Integer()

    _code_unique = models.Constraint('UNIQUE(code)', 'Product code must be unique.')