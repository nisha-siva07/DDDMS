from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from app.extensions import db
from app.models import User


def get_user_by_email(email):

    return User.query.filter_by(
        email=email
    ).first()


def create_user(full_name, email, password):

    user = User(
        full_name=full_name,
        email=email,
        password_hash=generate_password_hash(password),
        role="patient"
    )

    db.session.add(user)
    db.session.commit()

    return user


def verify_user_password(user, password):

    return check_password_hash(
        user.password_hash,
        password
    )
