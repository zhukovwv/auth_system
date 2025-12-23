from rest_framework.permissions import BasePermission
from django.contrib.auth.models import AnonymousUser

from core.access.models import UserRole
from core.access.services import user_has_permission


class HasRBACPermission(BasePermission):
    def has_permission(self, request, view):
        user = request.user

        if not user or isinstance(user, AnonymousUser):
            return False

        resource = getattr(view, "resource", None)
        action = getattr(view, "action_name", None)

        if not resource or not action:
            return False

        return user_has_permission(
            user=user,
            resource=resource,
            action=action,
        )

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        user = request.user

        if not user or isinstance(user, AnonymousUser):
            return False

        return UserRole.objects.filter(
            user=user,
            role__name="admin"
        ).exists()
