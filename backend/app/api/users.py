
from fastapi import APIRouter, Depends

from backend.app.models import User
from backend.app.security.dependencies import (
    get_current_user,
    require_role
)

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get("/me")
def get_my_profile(
    current_user: User = Depends(get_current_user)
):
    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
        "role": current_user.role.name
    }


@router.get("/admin-only")
def admin_only(
    current_user: User = Depends(require_role("Admin"))
):
    return {
        "message": "Welcome, Admin!",
        "user": current_user.name
    }
