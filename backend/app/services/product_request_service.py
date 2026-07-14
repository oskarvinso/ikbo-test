from typing import List, Optional

from app.models.product_request import ProductRequest, RequestStatus
from app.repositories.product_request_repository import ProductRequestRepository
from app.models.offer import OfferStatus


class ProductRequestService:
    @staticmethod
    def get_all() -> List[ProductRequest]:
        return ProductRequestRepository.find_all()

    @staticmethod
    def get_open() -> List[ProductRequest]:
        return ProductRequestRepository.find_open()

    @staticmethod
    def get_by_id(request_id: int) -> Optional[ProductRequest]:
        return ProductRequestRepository.find_by_id(request_id)

    @staticmethod
    def get_by_client(client_id: int) -> List[ProductRequest]:
        return ProductRequestRepository.find_by_client(client_id)

    @staticmethod
    def create(client_id: int, data: dict) -> ProductRequest:
        request = ProductRequest(
            client_id=client_id,
            title=data["title"],
            description=data.get("description", ""),
            quantity=data["quantity"],
        )
        return ProductRequestRepository.create(request)

    @staticmethod
    def update(request_id: int, user_id: int, data: dict) -> Optional[ProductRequest]:
        request = ProductRequestRepository.find_by_id(request_id)
        if not request:
            return None
        if request.client_id != user_id:
            return None

        if "title" in data:
            request.title = data["title"]
        if "description" in data:
            request.description = data["description"]
        if "quantity" in data:
            request.quantity = data["quantity"]

        return ProductRequestRepository.update(request)

    @staticmethod
    def delete(request_id: int, user_id: int) -> bool:
        request = ProductRequestRepository.find_by_id(request_id)
        if not request:
            return False
        if request.client_id != user_id:
            return False
        ProductRequestRepository.delete(request)
        return True

    @staticmethod
    def update_status(request_id: int, status: RequestStatus):
        request = ProductRequestRepository.find_by_id(request_id)
        if request:
            request.status = status
            ProductRequestRepository.update(request)
