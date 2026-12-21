from flask import Blueprint, request, jsonify
from sqlalchemy.exc import IntegrityError

from app.extensions import db
from app.services.auth_service import (
    get_user_by_email,
    create_user,
    verify_user_password
)


auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth"
)


# User registration
@auth_bp.route("/register", methods=["POST"])
def register():

    data = request.get_json(silent=True) or {}

    full_name = data.get("full_name", "").strip()
    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    if not full_name or not email or not password:
        return jsonify({
            "status": "error",
            "message": "All fields are required."
        }), 400

    if len(password) < 8:
        return jsonify({
            "status": "error",
            "message": "Password must contain at least 8 characters."
        }), 400

    if get_user_by_email(email):
        return jsonify({
            "status": "error",
            "message": "Email already registered."
        }), 409

    try:
        user = create_user(
            full_name,
            email,
            password
        )

    except IntegrityError:
        db.session.rollback()

        return jsonify({
            "status": "error",
            "message": "Email already registered."
        }), 409

    return jsonify({
        "status": "success",
        "message": "Registration successful.",
        "user_id": user.id
    }), 201


# User login
@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json(silent=True) or {}

    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    user = get_user_by_email(email)

    if not user or not verify_user_password(user, password):
        return jsonify({
            "status": "error",
            "message": "Invalid email or password."
        }), 401

    return jsonify({
        "status": "success",
        "message": "Login successful.",
        "user": {
            "id": user.id,
            "full_name": user.full_name,
            "email": user.email,
            "role": user.role
        }
    }), 200
