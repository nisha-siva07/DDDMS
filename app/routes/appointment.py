
from datetime import date, datetime

from flask import Blueprint, request, jsonify

from app.extensions import db
from app.models import Appointment, Doctor, Patient


appointment_bp = Blueprint(
    "appointment",
    __name__,
    url_prefix="/appointments"
)


@appointment_bp.route("/", methods=["POST"])
def book_appointment():

    data = request.get_json(silent=True) or {}

    patient_id = data.get("patient_id")
    doctor_id = data.get("doctor_id")
    appointment_date = data.get("appointment_date")
    appointment_time = data.get("appointment_time")
    reason = data.get("reason")

    if not all([
        patient_id,
        doctor_id,
        appointment_date,
        appointment_time
    ]):
        return jsonify({
            "status": "error",
            "message": "Required fields are missing."
        }), 400

    patient = db.session.get(Patient, patient_id)
    doctor = db.session.get(Doctor, doctor_id)

    if not patient or not doctor or not doctor.is_available:
        return jsonify({
            "status": "error",
            "message": "Invalid patient or unavailable doctor."
        }), 404

    try:
        booking_date = date.fromisoformat(appointment_date)
        booking_time = datetime.strptime(
            appointment_time, "%H:%M"
        ).time()
    except (ValueError, TypeError):
        return jsonify({
            "status": "error",
            "message": "Invalid date or time format."
        }), 400

    if booking_date < date.today():
        return jsonify({
            "status": "error",
            "message": "Appointment date cannot be in the past."
        }), 400

    appointment = Appointment(
        patient_id=patient_id,
        doctor_id=doctor_id,
        appointment_date=booking_date,
        appointment_time=booking_time,
        reason=reason,
        status="pending"
    )

    db.session.add(appointment)
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Appointment booked successfully.",
        "appointment_id": appointment.id
    }), 201


@appointment_bp.route("/<int:appointment_id>", methods=["GET"])
def get_appointment(appointment_id):

    appointment = db.session.get(
        Appointment, appointment_id
    )

    if not appointment:
        return jsonify({
            "status": "error",
            "message": "Appointment not found."
        }), 404

    return jsonify({
        "status": "success",
        "appointment": {
            "id": appointment.id,
            "patient_id": appointment.patient_id,
            "doctor_id": appointment.doctor_id,
            "appointment_date": (
                appointment.appointment_date.isoformat()
            ),
            "appointment_time": (
                appointment.appointment_time.strftime("%H:%M")
            ),
            "reason": appointment.reason,
            "status": appointment.status
        }
    }), 200
