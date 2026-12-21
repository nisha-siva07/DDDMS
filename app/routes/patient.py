from flask import Blueprint, jsonify

from app.services.patient_service import get_patient_by_id


patient_bp = Blueprint(
    "patient",
    __name__,
    url_prefix="/patients"
)


# Get patient details by ID
@patient_bp.route("/<int:patient_id>", methods=["GET"])
def get_patient(patient_id):

    patient = get_patient_by_id(patient_id)

    if not patient:
        return jsonify({
            "status": "error",
            "message": "Patient not found."
        }), 404

    return jsonify({
        "status": "success",
        "patient": {
            "id": patient.id,
            "name": patient.user.full_name,
            "email": patient.user.email,
            "phone_number": patient.phone_number,
            "date_of_birth": (
                patient.date_of_birth.isoformat()
                if patient.date_of_birth else None
            ),
            "gender": patient.gender,
            "blood_group": patient.blood_group,
            "address": patient.address
        }
    }), 200
