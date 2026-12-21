
from sqlalchemy import func

from app.extensions import db
from app.models import Review


# Get average rating and total reviews for a doctor
def get_doctor_rating(doctor_id):

    if not isinstance(doctor_id, int) or isinstance(doctor_id, bool) or doctor_id <= 0:
        return {
            "average_rating": 0,
            "total_reviews": 0
        }

    result = db.session.query(
        func.avg(Review.rating),
        func.count(Review.id)
    ).filter(
        Review.doctor_id == doctor_id
    ).first()

    if not result:
        return {
            "average_rating": 0,
            "total_reviews": 0
        }

    average_rating = result[0] or 0
    total_reviews = result[1] or 0

    return {
        "average_rating": round(float(average_rating), 2),
        "total_reviews": int(total_reviews)
    }
