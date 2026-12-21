
from datetime import date

from app.extensions import db


class Patient(db.Model):

    __tablename__ = "patients"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        unique=True,
        nullable=False
    )

    date_of_birth = db.Column(
        db.Date,
        nullable=True
    )

    gender = db.Column(
        db.String(20),
        nullable=True
    )

    phone_number = db.Column(
        db.String(15),
        nullable=True
    )

    address = db.Column(
        db.Text,
        nullable=True
    )

    blood_group = db.Column(
        db.String(5),
        nullable=True
    )

    created_at = db.Column(
        db.Date,
        default=date.today,
        nullable=False
    )

    user = db.relationship(
        "User",
        backref=db.backref("patient_profile", uselist=False)
    )

    def __repr__(self):
        return f"<Patient {self.id}>"
