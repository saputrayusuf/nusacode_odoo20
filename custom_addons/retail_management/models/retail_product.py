from odoo import models, fields

class RetailProduct(models.Model):
    _name = "retail.product"
    _description = "Retail Product"

    name = fields.Char(string="Name", required=True)
    price = fields.Float(string="Price")