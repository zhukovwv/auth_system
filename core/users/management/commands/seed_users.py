from django.core.management.base import BaseCommand

from core.users.models import User
from core.users.utils import hash_password

from core.access.models import (
    Role,
    UserRole,
    Permission,
    RolePermission,
)


class Command(BaseCommand):
    help = "Create admin user with full access and regular user without permissions"

    def handle(self, *args, **options):
        self.create_admin()
        self.create_regular_user()

    def create_admin(self):
        email = "admin@test.com"
        password = "admin123"

        admin_user, created = User.objects.get_or_create(
            email=email,
            defaults={
                "password_hash": hash_password(password),
                "first_name": "Admin",
                "last_name": "User",
            },
        )

        admin_role, _ = Role.objects.get_or_create(name="admin")

        UserRole.objects.get_or_create(
            user=admin_user,
            role=admin_role,
        )

        full_permission, _ = Permission.objects.get_or_create(
            resource="*",
            action="*",
        )

        RolePermission.objects.get_or_create(
            role=admin_role,
            permission=full_permission,
        )

        status = "created" if created else "exists"
        self.stdout.write(
            self.style.SUCCESS(
                f"[ADMIN] {status}: {email} / {password}"
            )
        )

    def create_regular_user(self):
        email = "user@test.com"
        password = "user123"

        user, created = User.objects.get_or_create(
            email=email,
            defaults={
                "password_hash": hash_password(password),
                "first_name": "Regular",
                "last_name": "User",
            },
        )

        status = "created" if created else "exists"
        self.stdout.write(
            self.style.WARNING(
                f"[USER] {status}: {email} / {password}"
            )
        )
