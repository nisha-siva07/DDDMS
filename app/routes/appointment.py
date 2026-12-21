
from datetime import date, datetime

from flask import Blueprint, request, jsonify
from sqlalchemy.exc import SQLAlchemyError

from app.extensions import db
from app.models import Appointment, Doctor, Patient
from app.services.appointment_service import (
    is_doctor_slot_available
)


appointment_bp = Blueprint(
    "appointment",
    __name__,
    url_prefix="/appointments"
)


# Book an appointment
@appointment_bp.route("/", methods=["POST"])
def book_appointment():

    if not request.is_json:
        return jsonify({
            "status": "error",
            "message": "JSON data is required."
        }), 400

    data = request.get_json(silent=True) or {}

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "Invalid request data."
        }), 400

    patient_id = data.get("patient_id")
    doctor_id = data.get("doctor_id")
    appointment_date = data.get("appointment_date")
    appointment_time = data.get("appointment_time")
    reason = data.get("reason")

    # Validate required fields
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

    # Validate IDs
    try:
        if isinstance(patient_id, bool) or isinstance(doctor_id, bool):
            raise ValueError

        patient_id = int(patient_id)
        doctor_id = int(doctor_id)

        if patient_id <= 0 or doctor_id <= 0:
            raise ValueError

    except (ValueError, TypeError):
        return jsonify({
            "status": "error",
            "message": "Invalid patient or doctor ID."
        }), 400

    # Validate date and time
    if not isinstance(appointment_date, str) or not isinstance(
        appointment_time, str
    ):
        return jsonify({
            "status": "error",
            "message": "Invalid date or time format."
        }), 400

    try:
        booking_date = date.fromisoformat(appointment_date)

        booking_time = datetime.strptime(
            appointment_time, "%H:%M"
        ).time()

        if booking_date.isoformat() != appointment_date:
            raise ValueError

        if booking_time.strftime("%H:%M") != appointment_time:
            raise ValueError

    except (ValueError, TypeError):
        return jsonify({
            "status": "error",
            "message": "Use YYYY-MM-DD for date and HH:MM for time."
        }), 400

    # Validate appointment reason
    if reason is not None and not isinstance(reason, str):
        return jsonify({
            "status": "error",
            "message": "Invalid appointment reason."
        }), 400

    if isinstance(reason, str):
        reason = reason.strip() or None

    # Prevent past appointments
    if booking_date < date.today():
        return jsonify({
            "status": "error",
            "message": "Appointment date cannot be in the past."
        }), 400

    # Validate patient and doctor
    patient = db.session.get(Patient, patient_id)
    doctor = db.session.get(Doctor, doctor_id)

    if not patient or not doctor or not doctor.is_available:
        return jsonify({
            "status": "error",
            "message": "Invalid patient or unavailable doctor."
        }), 404

    # Check doctor availability
    if not is_doctor_slot_available(
        doctor_id,
        booking_date,
        booking_time
    ):
        return jsonify({
            "status": "error",
            "message": "This appointment slot is already booked."
        }), 409

    # Create appointment
    appointment = Appointment(
        patient_id=patient_id,
        doctor_id=doctor_id,
        appointment_date=booking_date,
        appointment_time=booking_time,
        reason=reason,
        status="pending"
    )

    try:
        db.session.add(appointment)
        db.session.commit()

    except SQLAlchemyError:
        db.session.rollback()

        return jsonify({
            "status": "error",
            "message": "Unable to book appointment."
        }), 500

    return jsonify({
        "status": "success",
        "message": "Appointment booked successfully.",
        "appointment_id": appointment.id
    }), 201


# Retrieve appointment details
@appointment_bp.route(
    "/<int:appointment_id>",
    methods=["GET"]
)
def get_appointment(appointment_id):

    appointment = db.session.get(
        Appointment,
        appointment_id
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
