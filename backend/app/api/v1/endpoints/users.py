from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies.auth import require_roles
from app.dependencies.database import get_db
from app.models.user import User, UserRole
from app.schemas.user import UserAdminCreate, UserResponse, UserUpdate
from app.services.auth_service import AuthService
from app.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("", response_model=list[UserResponse])
def list_users(_: User = Depends(require_roles(UserRole.ADMIN)), db: Session = Depends(get_db)):
    return UserService(db).list()


@router.post("", response_model=UserResponse, status_code=201)
def create_user(payload: UserAdminCreate, _: User = Depends(require_roles(UserRole.ADMIN)), db: Session = Depends(get_db)):
    return AuthService(db).create_user(payload)


@router.patch("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, payload: UserUpdate, _: User = Depends(require_roles(UserRole.ADMIN)), db: Session = Depends(get_db)):
    return UserService(db).update(user_id, payload)

