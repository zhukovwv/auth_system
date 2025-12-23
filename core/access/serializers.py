from rest_framework import serializers

from core.access.models import Role


class RoleCreateSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=50)
    description = serializers.CharField(required=False, allow_blank=True)


class PermissionCreateSerializer(serializers.Serializer):
    resource = serializers.CharField(max_length=100)
    action = serializers.CharField(max_length=50)


class AssignPermissionSerializer(serializers.Serializer):
    role_id = serializers.IntegerField()
    permission_id = serializers.IntegerField()


class AssignRoleSerializer(serializers.Serializer):
    user_id = serializers.UUIDField()
    role_id = serializers.IntegerField()

class RoleListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ("id", "name")