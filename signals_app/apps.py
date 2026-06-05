from django.apps import AppConfig

class SignalsAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'signals_app'
    
    def ready(self):
        # Signals import kara fakt apps ready zalyavar
        from . import signals_q1
        from . import signals_q2
        from . import signals_q3