
from getpass import getpass

from sqlalchemy.orm import Session

from backend.app.database.connection import SessionLocal
from backend.app.models import User, Role
from backend.app.security.password import hash_password


def create_initial_admin():
    db: Session = SessionLocal()

    try:
        print("\n=== CyberSentinel AI: Initial Admin Setup ===")

        name = input("Enter admin name: ").strip()
        email = input("Enter admin email: ").strip().lower()
        password = getpass("Enter admin password: ")
        confirm_password = getpass("Confirm admin password: ")

        if not name or not email:
            print("Name and email are required.")
            return

        if len(password) < 8:
            print("Password must contain at least 8 characters.")
            return

        if password != confirm_password:
            print("Passwords do not match.")
            return

        existing_user = db.query(User).filter(
            User.email == email
        ).first()

        if existing_user:
            print("A user with this email already exists.")
            print("No changes were made.")
            return

        # Create all required roles if they do not exist
        role_details = {
            "Admin": "Full access to the platform",
            "Security Analyst": "Security monitoring and incident management",
            "Viewer": "Read-only access to security information"
        }

        roles = {}

        for role_name, description in role_details.items():
            role = db.query(Role).filter(
                Role.name == role_name
            ).first()

            if not role:
                role = Role(
                    name=role_name,
                    description=description
                )
                db.add(role)
                db.flush()

            roles[role_name] = role

        admin = User(
            name=name,
            email=email,
            password_hash=hash_password(password),
            role_id=roles["Admin"].id,
            is_active=1
        )

        db.add(admin)
        db.commit()

        print("\nAdmin account created successfully!")
        print("Name:", admin.name)
        print("Email:", admin.email)
        print("Role: Admin")

    except Exception as error:
        db.rollback()
        print("Admin creation failed:", error)

    finally:
        db.close()


if __name__ == "__main__":
    create_initial_admin()
