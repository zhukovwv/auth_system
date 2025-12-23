from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_spectacular.utils import extend_schema

from core.access.models import (
    Role,
    Permission,
    RolePermission,
    UserRole,
)
from core.access.permissions import IsAdmin
from core.access.serializers import (
    RoleCreateSerializer,
    PermissionCreateSerializer,
    AssignPermissionSerializer,
    AssignRoleSerializer, RoleListSerializer,
)

class RoleCreateView(APIView):
    permission_classes = [IsAdmin]
    serializer_class = RoleCreateSerializer

    @extend_schema(
        tags=["Admin"],
        request=RoleCreateSerializer,
        responses={201: None, 403: None},
    )
    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)

        Role.objects.create(**serializer.validated_data)

        return Response(status=status.HTTP_201_CREATED)


class PermissionCreateView(APIView):
    permission_classes = [IsAdmin]
    serializer_class = PermissionCreateSerializer

    @extend_schema(
        tags=["Admin"],
        request=PermissionCreateSerializer,
        responses={201: None, 403: None},
    )
    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)

        Permission.objects.create(**serializer.validated_data)

        return Response(status=status.HTTP_201_CREATED)


class AssignPermissionToRoleView(APIView):
    permission_classes = [IsAdmin]
    serializer_class = AssignPermissionSerializer

    @extend_schema(
        tags=["Admin"],
        request=AssignPermissionSerializer,
        responses={204: None, 403: None},
    )
    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)

        RolePermission.objects.get_or_create(
            role_id=serializer.validated_data["role_id"],
            permission_id=serializer.validated_data["permission_id"],
        )

        return Response(status=status.HTTP_204_NO_CONTENT)


class AssignRoleToUserView(APIView):
    permission_classes = [IsAdmin]
    serializer_class = AssignRoleSerializer

    @extend_schema(
        tags=["Admin"],
        request=AssignRoleSerializer,
        responses={204: None, 403: None},
    )
    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)

        UserRole.objects.get_or_create(
            user_id=serializer.validated_data["user_id"],
            role_id=serializer.validated_data["role_id"],
        )

        return Response(status=status.HTTP_204_NO_CONTENT)

class RoleListView(APIView):
    permission_classes = [IsAdmin]
    serializer_class = RoleListSerializer

    @extend_schema(
        tags=["Admin"],
        responses={200: RoleListSerializer(many=True), 403: None},
        summary="Get all roles",
        description="Returns list of all roles with their IDs",
    )
    def get(self, request):
        roles = Role.objects.all()
        serializer = self.serializer_class(roles, many=True)
        return Response(serializer.data)
