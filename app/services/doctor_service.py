from app.models import Doctor


def get_available_doctors():

    return Doctor.query.filter_by(
        is_available=True
    ).order_by(
        Doctor.specialization.asc()
    ).all()


def get_doctor_by_id(doctor_id):

    return Doctor.query.filter_by(
        id=doctor_id,
        is_available=True
    ).first()
