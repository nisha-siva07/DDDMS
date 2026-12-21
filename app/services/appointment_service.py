
from app.models import Appointment


def is_doctor_slot_available(
    doctor_id,
    appointment_date,
    appointment_time
):
    existing_appointment = Appointment.query.filter_by(
        doctor_id=doctor_id,
        appointment_date=appointment_date,
        appointment_time=appointment_time
    ).filter(
        Appointment.status.in_(["pending", "confirmed"])
    ).first()

    return existing_appointment is None
  
