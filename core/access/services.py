from core.access.models import Permission


def user_has_permission(*, user, resource: str, action: str) -> bool:
    permissions = (
        Permission.objects
        .filter(
            rolepermission__role__userrole__user=user
        )
        .distinct()
    )

    for perm in permissions:
        resource_match = perm.resource == "*" or perm.resource == resource
        action_match = perm.action == "*" or perm.action == action

        if resource_match and action_match:
            return True

    return False
