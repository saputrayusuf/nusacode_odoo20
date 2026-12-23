{
    'name': 'BengkelKu - Workshop Management',
    'version': '20.0.1.0.0',
    'summary': 'Motorcycle workshop customer management',
    'author': 'Yusuf saputra',
    'category': 'Services',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.access.csv',
        'data/ir_sequence.xml',
        'views/workshop_customer_views.xml',
        'views/workshop_product_views.xml',
        'views/workshop_sale_views.xml',
        'views/workshop_menus.xml',
    ],
    'installable': True,
    'application': True,
}