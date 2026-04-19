{
    'name': 'Core Base',
    'version': '1.0',
    'summary': 'Core system for ERP',
    'author': 'Mohamed Ashraf',
    'depends': ['base','mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/company_views.xml',
        'wizard_views/wizard_views.xml',
        'views/menu.xml',
        'views/project_views.xml',
        'views/task_views.xml',
        'views/cron.xml',
        'reports/project_report.xml',
        'reports/project_template.xml',
        'views/project_dashboard.xml',
        'data/sequence.xml',
        'views/project_budget_views.xml',
        'views/dashboard_menu.xml',
        'views/service_request_views.xml',

    ],
    'assets': {
        'web.assets_backend': [
            'core_base/static/src/js/dashboard.js',
            'core_base/static/src/xml/budget_dashboard.xml',
        ],
    },
    'installable': True,
    'application': True,
}