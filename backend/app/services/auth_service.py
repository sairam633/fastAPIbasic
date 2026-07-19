from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError, ForbiddenError, UnauthorizedError
from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    hash_password,
    hash_refresh_token_identifier,
    verify_password,
)
from app.models.refresh_token import RefreshToken
from app.models.user import User, UserRole
from app.repositories.user_repository import UserRepository
from app.schemas.auth import LoginRequest, RegisterRequest
from app.schemas.user import UserAdminCreate


class AuthService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.users = UserRepository(db)

    def register_employee(self, payload: RegisterRequest) -> tuple[User, str, str]:
        if self.users.get_by_email(payload.email):
            raise ConflictError("Email already registered")
        user = self.users.create(User(email=payload.email, password_hash=hash_password(payload.password), role=UserRole.EMPLOYEE))
        access = create_access_token(str(user.id), user.role.value)
        refresh, token_id, expires_at = create_refresh_token(str(user.id))
        self.users.save_refresh_token(RefreshToken(user_id=user.id, token_hash=hash_refresh_token_identifier(token_id), expires_at=expires_at))
        self.db.commit()
        return user, access, refresh

    def create_user(self, payload: UserAdminCreate) -> User:
        if payload.role == UserRole.ADMIN:
            raise ForbiddenError("Create the first admin with the script. Admin promotion should be deliberate.")
        if self.users.get_by_email(payload.email):
            raise ConflictError("Email already registered")
        user = self.users.create(User(email=payload.email, password_hash=hash_password(payload.password), role=payload.role))
        self.db.commit()
        return user

    def login(self, payload: LoginRequest) -> tuple[User, str, str]:
        user = self.users.get_by_email(payload.email)
        if not user or not verify_password(payload.password, user.password_hash):
            raise UnauthorizedError("Invalid email or password")
        if not user.is_active:
            raise ForbiddenError("User account is inactive")
        access = create_access_token(str(user.id), user.role.value)
        refresh, token_id, expires_at = create_refresh_token(str(user.id))
        self.users.save_refresh_token(RefreshToken(user_id=user.id, token_hash=hash_refresh_token_identifier(token_id), expires_at=expires_at))
        self.db.commit()
        return user, access, refresh

    def refresh(self, raw_refresh_token: str) -> tuple[User, str, str]:
        payload = decode_token(raw_refresh_token, "refresh")
        if not payload:
            raise UnauthorizedError("Invalid refresh token")
        token = self.users.get_refresh_token(hash_refresh_token_identifier(payload["jti"]))
        if not token or token.revoked or token.expires_at.replace(tzinfo=timezone.utc) < datetime.now(timezone.utc):
            raise UnauthorizedError("Refresh token expired or revoked")
        user = self.users.get(int(payload["sub"]))
        if not user or not user.is_active:
            raise UnauthorizedError("User not available")
        token.revoked = True
        access = create_access_token(str(user.id), user.role.value)
        refresh, token_id, expires_at = create_refresh_token(str(user.id))
        self.users.save_refresh_token(RefreshToken(user_id=user.id, token_hash=hash_refresh_token_identifier(token_id), expires_at=expires_at))
        self.db.commit()
        return user, access, refresh

    def logout(self, raw_refresh_token: str | None) -> None:
        if raw_refresh_token:
            payload = decode_token(raw_refresh_token, "refresh")
            if payload:
                token = self.users.get_refresh_token(hash_refresh_token_identifier(payload["jti"]))
                if token:
                    token.revoked = True
                    self.db.commit()

