from odoo import models, fields, api


class RetailCustomer(models.Model):
    _name = 'retail.customer'
    _description = 'Transaksi Retail'

    name = fields.Char('No. Customer', required=True)