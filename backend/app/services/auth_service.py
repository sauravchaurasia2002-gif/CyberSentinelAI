
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from backend.app.models import User, Role
from backend.app.schemas.auth import UserRegister, UserLogin
from backend.app.security.password import hash_password, verify_password
from backend.app.security.jwt_handler import create_access_token


def register_user(db: Session, user_data: UserRegister):
    # Check whether the email already exists
    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email is already registered"
        )

    # New registrations receive the least-privileged Viewer role
    viewer_role = db.query(Role).filter(
        Role.name == "Viewer"
    ).first()

    if not viewer_role:
        viewer_role = Role(
            name="Viewer",
            description="Read-only access to security information"
        )
        db.add(viewer_role)
        db.flush()

    # Hash the password before storing it
    new_user = User(
        name=user_data.name,
        email=user_data.email,
        password_hash=hash_password(user_data.password),
        role_id=viewer_role.id
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User registered successfully",
        "user_id": new_user.id,
        "name": new_user.name,
        "email": new_user.email,
        "role": viewer_role.name
    }


def login_user(db: Session, user_data: UserLogin):
    # Find the user by email
    user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    # Verify user and password
    if not user or not verify_password(
        user_data.password,
        user.password_hash
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Your account is inactive"
        )

    # Generate JWT token
    access_token = create_access_token({
        "sub": str(user.id)
    })

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
