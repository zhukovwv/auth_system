from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.permissions import AllowAny

from django.utils import timezone

from drf_spectacular.utils import extend_schema, OpenApiExample

from core.users.models import User
from core.users.utils import verify_password
from core.authjwt.models import TokenBlacklist
from core.authjwt.utils import (
    generate_access_token,
    generate_refresh_token,
    decode_token,
)

class LoginView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(
        auth=[],
        tags=["Auth"],
        summary="User login",
        description="Authenticate user by email and password and return JWT tokens.",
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
        examples=[
            OpenApiExample(
                "Success",
                value={
                    "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                    "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                },
                response_only=True,
                status_codes=["200"],
            )
        ],
    )
    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        if not email or not password:
            raise AuthenticationFailed("Email and password are required")

        try:
            user = User.objects.get(email=email, is_active=True)
        except User.DoesNotExist:
            raise AuthenticationFailed("Invalid credentials")

        if not verify_password(password, user.password_hash):
            raise AuthenticationFailed("Invalid credentials")

        return Response(
            {
                "access": generate_access_token(user.id),
                "refresh": generate_refresh_token(user.id),
            }
        )

class LogoutView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(
        auth=[],
        tags=["Auth"],
        summary="User logout",
        description="Invalidate refresh token by adding it to blacklist.",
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
    )
    def post(self, request):
        refresh = request.data.get("refresh")

        if not refresh:
            raise AuthenticationFailed("Refresh token is required")

        payload = decode_token(refresh)

        if payload.get("type") != "refresh":
            raise AuthenticationFailed("Invalid refresh token")

        TokenBlacklist.objects.create(
            refresh_token=refresh,
            expired_at=timezone.now(),
        )

        return Response(status=204)
