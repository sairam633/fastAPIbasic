from collections.abc import Callable

from fastapi import Cookie, Depends, Header, Response
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.exceptions import ForbiddenError, UnauthorizedError
from app.core.security import decode_token
from app.dependencies.database import get_db
from app.models.user import User, UserRole
from app.repositories.user_repository import UserRepository


def get_current_user(
    authorization: str | None = Header(default=None),
    access_token: str | None = Cookie(default=None, alias=settings.access_cookie_name),
    db: Session = Depends(get_db),
) -> User:
    token = access_token
    if authorization and authorization.lower().startswith("bearer "):
        token = authorization.split(" ", 1)[1]
    if not token:
        raise UnauthorizedError("Missing bearer token")
    payload = decode_token(token, "access")
    if not payload:
        raise UnauthorizedError("Invalid or expired access token")
    user = UserRepository(db).get(int(payload["sub"]))
    if not user or not user.is_active:
        raise UnauthorizedError("User not found or inactive")
    return user


def require_roles(*roles: UserRole) -> Callable[[User], User]:
    def dependency(current_user: User = Depends(get_current_user)) -> User:
        if current_user.role not in roles:
            raise ForbiddenError("Insufficient role")
        return current_user

    return dependency


def get_refresh_token_cookie(refresh_token: str | None = Cookie(default=None, alias=settings.refresh_cookie_name)) -> str:
    if not refresh_token:
        raise UnauthorizedError("Missing refresh token")
    return refresh_token


def set_refresh_cookie(response: Response, refresh_token: str) -> None:
    response.set_cookie(
        key=settings.refresh_cookie_name,
        value=refresh_token,
        httponly=True,
        secure=settings.app_env == "production",
        samesite="lax",
        max_age=settings.refresh_token_expire_days * 24 * 60 * 60,
        path="/api/v1/auth",
    )


def set_access_cookie(response: Response, access_token: str) -> None:
    response.set_cookie(
        key=settings.access_cookie_name,
        value=access_token,
        httponly=True,
        secure=settings.app_env == "production",
        samesite="lax",
        max_age=settings.access_token_expire_minutes * 60,
        path="/api/v1",
    )


def clear_refresh_cookie(response: Response) -> None:
    response.delete_cookie(key=settings.refresh_cookie_name, path="/api/v1/auth")


def clear_access_cookie(response: Response) -> None:
    response.delete_cookie(key=settings.access_cookie_name, path="/api/v1")
