from typing import List, Optional

from app import db
from app.models.product_request import ProductRequest, RequestStatus


class ProductRequestRepository:
    @staticmethod
    def find_by_id(request_id: int) -> Optional[ProductRequest]:
        return ProductRequest.query.get(request_id)

    @staticmethod
    def find_by_client(client_id: int) -> List[ProductRequest]:
        return (
            ProductRequest.query.filter_by(client_id=client_id)
            .order_by(ProductRequest.created_at.desc())
            .all()
        )

    @staticmethod
    def find_all() -> List[ProductRequest]:
        return ProductRequest.query.order_by(ProductRequest.created_at.desc()).all()

    @staticmethod
    def find_open() -> List[ProductRequest]:
        return (
            ProductRequest.query.filter_by(status=RequestStatus.OPEN)
            .order_by(ProductRequest.created_at.desc())
            .all()
        )

    @staticmethod
    def create(request: ProductRequest) -> ProductRequest:
        db.session.add(request)
        db.session.commit()
        return request

    @staticmethod
    def update(request: ProductRequest) -> ProductRequest:
        db.session.commit()
        return request

    @staticmethod
    def delete(request: ProductRequest):
        db.session.delete(request)
        db.session.commit()
