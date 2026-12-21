from app.models import Patient


def get_patient_by_id(patient_id):

    return Patient.query.filter_by(
        id=patient_id
    ).first()


def get_all_patients():

    return Patient.query.order_by(
        Patient.created_at.desc()
    ).all()
