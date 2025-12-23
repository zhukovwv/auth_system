from core.users.models import User
from core.users.utils import hash_password


def create_user(
    *,
    email: str,
    password: str,
    first_name: str,
    last_name: str,
    middle_name: str | None = None
) -> User:
    return User.objects.create(
        email=email,
        password_hash=hash_password(password),
        first_name=first_name,
        last_name=last_name,
        middle_name=middle_name,
    )
