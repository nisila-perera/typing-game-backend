from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm

from app.api.deps import DbSession, get_current_user
from app.core.security import create_access_token
from app.models.user import User
from app.schemas.auth import TokenResponse, UserCreate, UserLogin, UserResponse
from app.services.user_service import UserService

router = APIRouter()


@router.post("/register", response_model=UserResponse, status_code=201)
def register(payload: UserCreate, db: DbSession) -> UserResponse:
    user = UserService(db).create_user(payload)
    return UserResponse.model_validate(user)


@router.post("/login", response_model=TokenResponse)
def login(payload: UserLogin, db: DbSession) -> TokenResponse:
    user = UserService(db).authenticate_user(payload.email, payload.password)
    token = create_access_token(user.email)
    return TokenResponse(access_token=token, user=UserResponse.model_validate(user))


@router.post("/token", response_model=TokenResponse, include_in_schema=False)
def token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: DbSession,
) -> TokenResponse:
    """OAuth2 password-flow endpoint used by Swagger UI's Authorize dialog.
    The `username` field is treated as the user's email address."""
    user = UserService(db).authenticate_user(form_data.username, form_data.password)
    token_str = create_access_token(user.email)
    return TokenResponse(access_token=token_str, user=UserResponse.model_validate(user))


@router.get("/me", response_model=UserResponse)
def me(current_user: Annotated[User, Depends(get_current_user)]) -> UserResponse:
    return UserResponse.model_validate(current_user)
