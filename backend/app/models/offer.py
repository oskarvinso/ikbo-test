import enum
from datetime import datetime, timezone

from app import db


class OfferStatus(enum.Enum):
    PENDING = "PENDING"
    ACCEPTED = "ACCEPTED"
    REJECTED = "REJECTED"
    COUNTER = "COUNTER"


class Offer(db.Model):
    __tablename__ = "offers"

    id = db.Column(db.Integer, primary_key=True)
    supplier_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    request_id = db.Column(
        db.Integer, db.ForeignKey("product_requests.id"), nullable=False
    )
    price = db.Column(db.Numeric(10, 2), nullable=False)
    comments = db.Column(db.Text, nullable=True)
    status = db.Column(
        db.Enum(OfferStatus), nullable=False, default=OfferStatus.PENDING
    )
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    counter_offers = db.relationship(
        "CounterOffer", backref="offer", lazy=True, cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Offer {self.id} - {self.status.value}>"
