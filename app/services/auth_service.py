
from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from app.extensions import db
from app.models import User


# Get user by email
def get_user_by_email(email):

    if not isinstance(email, str):
        return None

    email = email.strip().lower()

    return User.query.filter_by(
        email=email
    ).first()


# Create a new patient user
def create_user(full_name, email, password):

    if not isinstance(full_name, str):
        raise ValueError("Invalid name.")

    if not isinstance(email, str):
        raise ValueError("Invalid email.")

    if not isinstance(password, str):
        raise ValueError("Invalid password.")

    full_name = full_name.strip()
    email = email.strip().lower()

    if not full_name or not email or not password:
        raise ValueError("All fields are required.")

    if len(password) < 8:
        raise ValueError("Password must contain at least 8 characters.")

    user = User(
        full_name=full_name,
        email=email,
        password_hash=generate_password_hash(password),
        role="patient"
    )

    db.session.add(user)
    db.session.commit()

    return user


# Verify user password
def verify_user_password(user, password):

    if not user or not isinstance(password, str):
        return False

    return check_password_hash(
        user.password_hash,
        password
    )
