
from flask import (
    Blueprint,
    request,
    jsonify,
    render_template,
    redirect,
    url_for,
    session
)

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


# Available user roles
VALID_ROLES = {
    "patient",
    "doctor",
    "admin"
}


# Login template mapping
LOGIN_TEMPLATES = {
    "patient": "patient_login.html",
    "doctor": "doctor_login.html",
    "admin": "admin_login.html"
}


# Display login pages
@auth_bp.route("/login/<role>", methods=["GET"])
def login_page(role):

    role = role.lower()

    if role not in VALID_ROLES:
        return "Login page not found.", 404

    return render_template(
        LOGIN_TEMPLATES[role],
        role=role,
        error=None
    )


# User registration API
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

    is_json = request.is_json

    if is_json:
        data = request.get_json(silent=True) or {}
    else:
        data = request.form

    email = data.get("email", "").strip().lower()
    password = data.get("password", "")
    requested_role = data.get("role", "").strip().lower()

    # Validate requested role
    if requested_role not in VALID_ROLES:

        message = "Invalid login request."

        if is_json:
            return jsonify({
                "status": "error",
                "message": message
            }), 400

        return "Invalid login request.", 400

    # Validate input
    if not email or not password:

        message = "Email and password are required."

        if is_json:
            return jsonify({
                "status": "error",
                "message": message
            }), 400

        return render_template(
            LOGIN_TEMPLATES[requested_role],
            role=requested_role,
            error=message
        ), 400

    # Retrieve user
    user = get_user_by_email(email)

    # Verify credentials
    if not user or not verify_user_password(user, password):

        message = "Invalid email or password."

        if is_json:
            return jsonify({
                "status": "error",
                "message": message
            }), 401

        return render_template(
            LOGIN_TEMPLATES[requested_role],
            role=requested_role,
            error=message
        ), 401

    # Verify requested role against database role
    if user.role != requested_role:

        message = "Invalid email or password."

        if is_json:
            return jsonify({
                "status": "error",
                "message": message
            }), 401

        return render_template(
            LOGIN_TEMPLATES[requested_role],
            role=requested_role,
            error=message
        ), 401

    # Clear previous session
    session.clear()

    # Enable permanent session
    session.permanent = True

    # Store authenticated user information
    session["user_id"] = user.id
    session["user_role"] = user.role

    # JSON API response
    if is_json:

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

    # Temporary redirect until dashboards are implemented
    return redirect(url_for("home"))


# User logout
@auth_bp.route("/logout", methods=["POST"])
def logout():

    session.clear()

    if request.is_json:
        return jsonify({
            "status": "success",
            "message": "Logout successful."
        }), 200

    return redirect(url_for("home"))
