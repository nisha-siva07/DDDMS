
from app.models import Appointment


# Check doctor appointment slot availability
def is_doctor_slot_available(
    doctor_id,
    appointment_date,
    appointment_time
):

    if (
        not isinstance(doctor_id, int)
        or isinstance(doctor_id, bool)
        or doctor_id <= 0
        or appointment_date is None
        or appointment_time is None
    ):
        return False

    existing_appointment = Appointment.query.filter_by(
        doctor_id=doctor_id,
        appointment_date=appointment_date,
        appointment_time=appointment_time
    ).filter(
        Appointment.status.in_(["pending", "confirmed"])
    ).first()

    return existing_appointment is None
