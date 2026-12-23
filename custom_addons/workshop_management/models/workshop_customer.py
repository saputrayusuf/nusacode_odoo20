from odoo import fields, models


class WorkshopCustomer(models.Model):
    _name = 'workshop.customer'
    _description = 'Workshop Customer'
    _order = 'name'

    name = fields.Char(string='Name', required=True)
    phone = fields.Char(string='Phone', required=True)
    email = fields.Char(string='Email')
    address = fields.Text(string='Address')
    plate_number = fields.Char(string='Plate Number', required=True)
    motorcycle_brand = fields.Selection([
        ('honda', 'Honda'),
        ('yamaha', 'Yamaha'),
        ('suzuki', 'Suzuki'),
        ('kawasaki', 'Kawasaki'),
        ('other', 'Other'),
    ], string='Motorcycle Brand', default='honda')
    last_service_date = fields.Date(string='Last Service Date')
    active = fields.Boolean(string='Active', default=True)

    _plate_number_unique = models.Constraint(
        'UNIQUE(plate_number)',
        'This plate number is already registered.',
    )