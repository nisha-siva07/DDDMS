from app.routes.auth import auth_bp
from app.routes.doctor import doctor_bp
from app.routes.patient import patient_bp
from app.routes.admin import admin_bp
from app.routes.appointment import appointment_bp
from app.routes.review import review_bp


def register_routes(app):

    app.register_blueprint(auth_bp)
    app.register_blueprint(doctor_bp)
    app.register_blueprint(patient_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(appointment_bp)
    app.register_blueprint(review_bp)
