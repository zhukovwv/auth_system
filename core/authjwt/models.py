from django.db import models


class TokenBlacklist(models.Model):
    refresh_token = models.TextField(unique=True)
    expired_at = models.DateTimeField()

    class Meta:
        db_table = "token_blacklist"
