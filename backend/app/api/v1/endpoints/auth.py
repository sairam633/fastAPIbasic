from fastapi import APIRouter, Cookie, Depends, Response, status
from sqlalchemy.orm import Session

from app.core.config import settings
from app.dependencies.auth import clear_access_cookie, clear_refresh_cookie, get_current_user, get_refresh_token_cookie, set_access_cookie, set_refresh_cookie
from app.dependencies.database import get_db
from app.models.user import User
from app.schemas.auth import LoginRequest, RegisterRequest, TokenResponse
from app.schemas.common import MessageResponse
from app.schemas.user import UserResponse
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
def register(payload: RegisterRequest, response: Response, db: Session = Depends(get_db)) -> TokenResponse:
    user, access, refresh = AuthService(db).register_employee(payload)
    set_access_cookie(response, access)
    set_refresh_cookie(response, refresh)
    return TokenResponse(access_token=access, user=UserResponse.model_validate(user))


@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, response: Response, db: Session = Depends(get_db)) -> TokenResponse:
    user, access, refresh = AuthService(db).login(payload)
    set_access_cookie(response, access)
    set_refresh_cookie(response, refresh)
    return TokenResponse(access_token=access, user=UserResponse.model_validate(user))


@router.post("/refresh", response_model=TokenResponse)
def refresh_token(
    response: Response,
    refresh_token: str = Depends(get_refresh_token_cookie),
    db: Session = Depends(get_db),
) -> TokenResponse:
    user, access, refresh = AuthService(db).refresh(refresh_token)
    set_access_cookie(response, access)
    set_refresh_cookie(response, refresh)
    return TokenResponse(access_token=access, user=UserResponse.model_validate(user))


@router.post("/logout", response_model=MessageResponse)
def logout(
    response: Response,
    refresh_token: str | None = Cookie(default=None, alias=settings.refresh_cookie_name),
    db: Session = Depends(get_db),
) -> MessageResponse:
    AuthService(db).logout(refresh_token)
    clear_access_cookie(response)
    clear_refresh_cookie(response)
    return MessageResponse(message="Logged out")


@router.get("/me", response_model=UserResponse)
def me(current_user: User = Depends(get_current_user)) -> User:
    return current_user
