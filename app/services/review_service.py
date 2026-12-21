from sqlalchemy import func

from app.extensions import db
from app.models import Review


def get_doctor_rating(doctor_id):

    result = db.session.query(
        func.avg(Review.rating),
        func.count(Review.id)
    ).filter(
        Review.doctor_id == doctor_id
    ).first()

    average_rating = result[0] or 0
    total_reviews = result[1] or 0

    return {
        "average_rating": round(float(average_rating), 2),
        "total_reviews": total_reviews
    }
