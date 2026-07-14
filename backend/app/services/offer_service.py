from typing import List, Optional

from app.models.offer import Offer, OfferStatus
from app.models.counter_offer import CounterOffer
from app.models.product_request import RequestStatus
from app.repositories.offer_repository import OfferRepository
from app.repositories.product_request_repository import ProductRequestRepository


class OfferService:
    @staticmethod
    def get_all() -> List[Offer]:
        return OfferRepository.find_all()

    @staticmethod
    def get_by_id(offer_id: int) -> Optional[Offer]:
        return OfferRepository.find_by_id(offer_id)

    @staticmethod
    def get_by_request(request_id: int) -> List[Offer]:
        return OfferRepository.find_by_request(request_id)

    @staticmethod
    def get_by_supplier(supplier_id: int) -> List[Offer]:
        return OfferRepository.find_by_supplier(supplier_id)

    @staticmethod
    def create(supplier_id: int, data: dict) -> Optional[Offer]:
        request = ProductRequestRepository.find_by_id(data["request_id"])
        if not request:
            return None
        if request.status == RequestStatus.CLOSED:
            return None

        offer = Offer(
            supplier_id=supplier_id,
            request_id=data["request_id"],
            price=data["price"],
            comments=data.get("comments", ""),
        )
        saved = OfferRepository.create(offer)

        if request.status == RequestStatus.OPEN:
            request.status = RequestStatus.NEGOTIATING
            ProductRequestRepository.update(request)

        return saved

    @staticmethod
    def accept(offer_id: int, user_id: int) -> Optional[Offer]:
        offer = OfferRepository.find_by_id(offer_id)
        if not offer:
            return None
        request = ProductRequestRepository.find_by_id(offer.request_id)
        if not request or request.client_id != user_id:
            return None

        offer.status = OfferStatus.ACCEPTED
        OfferRepository.update(offer)

        other_offers = OfferRepository.find_by_request(offer.request_id)
        for o in other_offers:
            if o.id != offer.id and o.status == OfferStatus.PENDING:
                o.status = OfferStatus.REJECTED
                OfferRepository.update(o)

        request.status = RequestStatus.CLOSED
        ProductRequestRepository.update(request)

        return offer

    @staticmethod
    def reject(offer_id: int, user_id: int) -> Optional[Offer]:
        offer = OfferRepository.find_by_id(offer_id)
        if not offer:
            return None
        request = ProductRequestRepository.find_by_id(offer.request_id)
        if not request or request.client_id != user_id:
            return None

        offer.status = OfferStatus.REJECTED
        OfferRepository.update(offer)

        pending = [
            o
            for o in OfferRepository.find_by_request(offer.request_id)
            if o.status == OfferStatus.PENDING
        ]
        if not pending:
            request.status = RequestStatus.CLOSED
            ProductRequestRepository.update(request)

        return offer

    @staticmethod
    def counter(offer_id: int, user_id: int, data: dict) -> Optional[CounterOffer]:
        offer = OfferRepository.find_by_id(offer_id)
        if not offer:
            return None
        request = ProductRequestRepository.find_by_id(offer.request_id)
        if not request or request.client_id != user_id:
            return None

        counter = CounterOffer(
            offer_id=offer.id,
            price=data["price"],
            message=data.get("message", ""),
        )
        offer.status = OfferStatus.COUNTER
        OfferRepository.update(offer)

        from app import db

        db.session.add(counter)
        db.session.commit()
        return counter
