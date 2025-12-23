from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import AuthenticationFailed
from core.users.models import User
from core.users.utils import verify_password
from core.authjwt.utils import generate_access_token, generate_refresh_token
from django.utils import timezone
from core.authjwt.models import TokenBlacklist
from core.authjwt.utils import decode_token
from drf_spectacular.utils import extend_schema


class LoginView(APIView):

    @extend_schema(
        request={
            "application/json": {
                "type": "object",
                "properties": {
                    "email": {"type": "string"},
                    "password": {"type": "string"},
                },
                "required": ["email", "password"],
            }
        },
        responses={
            200: {
                "type": "object",
                "properties": {
                    "access": {"type": "string"},
                    "refresh": {"type": "string"},
                },
            }
        },
        tags=["Auth"],
    )
    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        try:
            user = User.objects.get(email=email, is_active=True)
        except User.DoesNotExist:
            raise AuthenticationFailed("Invalid credentials")

        if not verify_password(password, user.password_hash):
            raise AuthenticationFailed("Invalid credentials")

        return Response({
            "access": generate_access_token(user.id),
            "refresh": generate_refresh_token(user.id),
        })


class LogoutView(APIView):
    @extend_schema(
        request={
            "application/json": {
                "type": "object",
                "properties": {
                    "refresh": {"type": "string"},
                },
                "required": ["refresh"],
            }
        },
        responses={204: None},
        tags=["Auth"],
    )
    def post(self, request):
        refresh = request.data.get("refresh")

        payload = decode_token(refresh)

        if payload.get("type") != "refresh":
            raise AuthenticationFailed("Invalid refresh token")

        TokenBlacklist.objects.create(
            refresh_token=refresh,
            expired_at=timezone.now()
        )

        return Response(status=204)
