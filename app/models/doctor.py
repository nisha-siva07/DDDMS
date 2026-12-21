
from app.extensions import db


class Doctor(db.Model):

    __tablename__ = "doctors"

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

    specialization = db.Column(
        db.String(100),
        nullable=False
    )

    qualification = db.Column(
        db.String(150),
        nullable=False
    )

    experience_years = db.Column(
        db.Integer,
        nullable=False,
        default=0
    )

    consultation_fee = db.Column(
        db.Numeric(10, 2),
        nullable=False,
        default=0
    )

    clinic_address = db.Column(
        db.Text,
        nullable=True
    )

    is_available = db.Column(
        db.Boolean,
        default=True,
        nullable=False
    )

    user = db.relationship(
        "User",
        backref=db.backref("doctor_profile", uselist=False)
    )

    def __repr__(self):
        return f"<Doctor {self.id}: {self.specialization}>"
