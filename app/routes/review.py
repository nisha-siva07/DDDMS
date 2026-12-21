
from flask import Blueprint, jsonify

from app.models import Doctor, Review
from app.services.review_service import get_doctor_rating


review_bp = Blueprint(
    "review",
    __name__,
    url_prefix="/reviews"
)


# Get all reviews for a doctor
@review_bp.route(
    "/doctor/<int:doctor_id>",
    methods=["GET"]
)
def get_doctor_reviews(doctor_id):

    doctor = Doctor.query.filter_by(
        id=doctor_id
    ).first()

    if not doctor:
        return jsonify({
            "status": "error",
            "message": "Doctor not found."
        }), 404

    reviews = Review.query.filter_by(
        doctor_id=doctor_id
    ).order_by(
        Review.created_at.desc()
    ).all()

    rating_summary = get_doctor_rating(doctor_id)

    result = []

    for review in reviews:
        result.append({
            "id": review.id,
            "rating": review.rating,
            "comment": review.comment,
            "created_at": (
                review.created_at.isoformat()
                if review.created_at else None
            )
        })

    return jsonify({
        "status": "success",
        "doctor_id": doctor_id,
        "rating_summary": rating_summary or {},
        "count": len(result),
        "reviews": result
    }), 200
