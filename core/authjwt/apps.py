from django.apps import AppConfig


class AuthjwtConfig(AppConfig):
    name = "core.authjwt"

    def ready(self):
        import core.authjwt.schema  # noqa
