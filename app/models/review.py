
from datetime import datetime

from app.extensions import db


class Review(db.Model):

    __tablename__ = "reviews"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    patient_id = db.Column(
        db.Integer,
        db.ForeignKey("patients.id"),
        nullable=False
    )

    doctor_id = db.Column(
        db.Integer,
        db.ForeignKey("doctors.id"),
        nullable=False
    )

    rating = db.Column(
        db.Integer,
        nullable=False
    )

    comment = db.Column(
        db.Text,
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    patient = db.relationship(
        "Patient",
        backref=db.backref("reviews", lazy=True)
    )

    doctor = db.relationship(
        "Doctor",
        backref=db.backref("reviews", lazy=True)
    )

    def __repr__(self):
        return f"<Review {self.id}: {self.rating}/5>"
