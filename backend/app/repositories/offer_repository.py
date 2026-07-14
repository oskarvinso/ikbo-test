from typing import List, Optional

from app import db
from app.models.offer import Offer, OfferStatus


class OfferRepository:
    @staticmethod
    def find_by_id(offer_id: int) -> Optional[Offer]:
        return Offer.query.get(offer_id)

    @staticmethod
    def find_by_request(request_id: int) -> List[Offer]:
        return (
            Offer.query.filter_by(request_id=request_id)
            .order_by(Offer.created_at.desc())
            .all()
        )

    @staticmethod
    def find_by_supplier(supplier_id: int) -> List[Offer]:
        return (
            Offer.query.filter_by(supplier_id=supplier_id)
            .order_by(Offer.created_at.desc())
            .all()
        )

    @staticmethod
    def find_all() -> List[Offer]:
        return Offer.query.order_by(Offer.created_at.desc()).all()

    @staticmethod
    def create(offer: Offer) -> Offer:
        db.session.add(offer)
        db.session.commit()
        return offer

    @staticmethod
    def update(offer: Offer) -> Offer:
        db.session.commit()
        return offer
