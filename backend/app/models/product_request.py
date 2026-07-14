import enum
from datetime import datetime, timezone

from app import db


class RequestStatus(enum.Enum):
    OPEN = "OPEN"
    NEGOTIATING = "NEGOTIATING"
    CLOSED = "CLOSED"


class ProductRequest(db.Model):
    __tablename__ = "product_requests"

    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    quantity = db.Column(db.Integer, nullable=False)
    status = db.Column(
        db.Enum(RequestStatus), nullable=False, default=RequestStatus.OPEN
    )
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    offers = db.relationship("Offer", backref="request", lazy=True, cascade="all, delete-orphan")

    def __repr__(self):
        return f"<ProductRequest {self.title}>"
