from core.access.models import Permission, UserRole


def user_has_permission(*, user, resource: str, action: str) -> bool:
    roles = UserRole.objects.filter(user=user).values_list("role_id", flat=True)

    return Permission.objects.filter(
        rolepermission__role_id__in=roles,
        resource=resource,
        action=action
    ).exists()
