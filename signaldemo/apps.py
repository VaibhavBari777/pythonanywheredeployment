from django.apps import AppConfig

class SignaldemoConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'signaldemo'

    def ready(self):
        import signaldemo.signals  # ← Load signals