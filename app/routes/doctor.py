from flask import Blueprint, jsonify

from app.services.doctor_service import (
    get_available_doctors,
    get_doctor_by_id
)


doctor_bp = Blueprint(
    "doctor",
    __name__,
    url_prefix="/doctors"
)


# Get all available doctors
@doctor_bp.route("/", methods=["GET"])
def get_doctors():

    doctors = get_available_doctors()

    result = []

    for doctor in doctors:
        result.append({
            "id": doctor.id,
            "name": doctor.user.full_name,
            "specialization": doctor.specialization,
            "qualification": doctor.qualification,
            "experience_years": doctor.experience_years,
            "consultation_fee": float(doctor.consultation_fee),
            "clinic_address": doctor.clinic_address
        })

    return jsonify({
        "status": "success",
        "count": len(result),
        "doctors": result
    }), 200


# Get doctor details by ID
@doctor_bp.route("/<int:doctor_id>", methods=["GET"])
def get_doctor(doctor_id):

    doctor = get_doctor_by_id(doctor_id)

    if not doctor:
        return jsonify({
            "status": "error",
            "message": "Doctor not found."
        }), 404

    return jsonify({
        "status": "success",
        "doctor": {
            "id": doctor.id,
            "name": doctor.user.full_name,
            "specialization": doctor.specialization,
            "qualification": doctor.qualification,
            "experience_years": doctor.experience_years,
            "consultation_fee": float(doctor.consultation_fee),
            "clinic_address": doctor.clinic_address
        }
    }), 200
