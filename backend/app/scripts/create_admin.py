import getpass
import os

from app.core.security import hash_password
from app.db.session import create_session
from app.models.user import User, UserRole
from app.repositories.user_repository import UserRepository


def main() -> None:
    email = os.getenv("ADMIN_EMAIL") or input("Admin email: ").strip()
    password = os.getenv("ADMIN_PASSWORD") or getpass.getpass("Admin password: ")
    if len(password) < 8:
        raise ValueError("Admin password must be at least 8 characters")

    db = create_session()
    try:
        users = UserRepository(db)
        existing = users.get_by_email(email)
        if existing:
            existing.role = UserRole.ADMIN
            existing.password_hash = hash_password(password)
            existing.is_active = True
            print(f"Updated existing user as admin: {email}")
        else:
            users.create(User(email=email, password_hash=hash_password(password), role=UserRole.ADMIN, is_active=True))
            print(f"Created admin user: {email}")
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()

