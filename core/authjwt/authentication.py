from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from core.authjwt.utils import decode_token
from core.users.models import User


class JWTAuthentication(BaseAuthentication):
    def authenticate(self, request):
        header = request.headers.get("Authorization")
        if not header:
            return None

        if not header.startswith("Bearer "):
            raise AuthenticationFailed("Invalid token header")

        token = header.split(" ")[1]

        try:
            payload = decode_token(token)
        except Exception:
            raise AuthenticationFailed("Invalid or expired token")

        if payload.get("type") != "access":
            raise AuthenticationFailed("Invalid access token")

        try:
            user = User.objects.get(id=payload["user_id"], is_active=True)
        except User.DoesNotExist:
            raise AuthenticationFailed("User not found")

        return (user, None)
