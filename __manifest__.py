{
    'name': 'CRM Unanswered Messages',
    'version': '19.0.1.0.0',
    'category': 'Sales/CRM',
    'summary': 'Identifica leads con mensajes de clientes sin responder',
    'description': """
        Agrega un campo computado en CRM que detecta si el último mensaje
        del chatter fue escrito por un contacto externo (no usuario interno),
        permitiendo identificar rápidamente leads con mensajes sin responder.
    """,
    'author': 'Victor Bastías',
    'website': 'https://vicbas.com',
    'support': 'contacto@vicbas.com',
    'license': 'LGPL-3',
    'depends': ['crm'],
    'data': [
        'views/crm_lead_views.xml',
    ],
    'installable': True,
    'application': False,
}
