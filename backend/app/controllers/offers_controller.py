from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.middleware.roles import role_required
from app.services.offer_service import OfferService

bp = Blueprint("offers", __name__)


@bp.route("", methods=["POST"])
@jwt_required()
@role_required("SUPPLIER")
def create_offer():
    user_id = get_jwt_identity()
    data = request.get_json()
    if not data or "request_id" not in data or "price" not in data:
        return jsonify({"error": "request_id and price are required"}), 400

    offer = OfferService.create(user_id, data)
    if not offer:
        return jsonify({"error": "Request not found or closed"}), 400

    return jsonify({
        "id": offer.id,
        "supplier_id": offer.supplier_id,
        "request_id": offer.request_id,
        "price": float(offer.price),
        "comments": offer.comments,
        "status": offer.status.value,
    }), 201


@bp.route("", methods=["GET"])
@jwt_required()
def list_offers():
    user_id = get_jwt_identity()
    from app.models.user import User, UserRole

    user = User.query.get(user_id)
    if user.role == UserRole.SUPPLIER:
        offers = OfferService.get_by_supplier(user_id)
    else:
        offers = OfferService.get_all()

    return jsonify([
        {
            "id": o.id,
            "supplier_id": o.supplier_id,
            "supplier": {"id": o.supplier.id, "name": o.supplier.name} if o.supplier else None,
            "request_id": o.request_id,
            "request": {"id": o.request.id, "title": o.request.title} if o.request else None,
            "price": float(o.price),
            "comments": o.comments,
            "status": o.status.value,
            "created_at": o.created_at.isoformat() if o.created_at else None,
        }
        for o in offers
    ])


@bp.route("/<int:offer_id>", methods=["GET"])
@jwt_required()
def get_offer(offer_id):
    offer = OfferService.get_by_id(offer_id)
    if not offer:
        return jsonify({"error": "Offer not found"}), 404

    return jsonify({
        "id": offer.id,
        "supplier_id": offer.supplier_id,
        "supplier": {"id": offer.supplier.id, "name": offer.supplier.name} if offer.supplier else None,
        "request_id": offer.request_id,
        "request": {"id": offer.request.id, "title": offer.request.title} if offer.request else None,
        "price": float(offer.price),
        "comments": offer.comments,
        "status": offer.status.value,
        "counter_offers": [
            {
                "id": co.id,
                "price": float(co.price),
                "message": co.message,
                "created_at": co.created_at.isoformat() if co.created_at else None,
            }
            for co in offer.counter_offers
        ],
        "created_at": offer.created_at.isoformat() if offer.created_at else None,
    })


@bp.route("/<int:offer_id>/accept", methods=["POST"])
@jwt_required()
@role_required("CLIENT")
def accept_offer(offer_id):
    user_id = get_jwt_identity()
    offer = OfferService.accept(offer_id, user_id)
    if not offer:
        return jsonify({"error": "Offer not found or not authorized"}), 404
    return jsonify({"message": "Offer accepted", "status": offer.status.value})


@bp.route("/<int:offer_id>/reject", methods=["POST"])
@jwt_required()
@role_required("CLIENT")
def reject_offer(offer_id):
    user_id = get_jwt_identity()
    offer = OfferService.reject(offer_id, user_id)
    if not offer:
        return jsonify({"error": "Offer not found or not authorized"}), 404
    return jsonify({"message": "Offer rejected", "status": offer.status.value})


@bp.route("/<int:offer_id>/counter", methods=["POST"])
@jwt_required()
@role_required("CLIENT")
def counter_offer(offer_id):
    user_id = get_jwt_identity()
    data = request.get_json()
    if not data or "price" not in data:
        return jsonify({"error": "Price is required"}), 400

    counter = OfferService.counter(offer_id, user_id, data)
    if not counter:
        return jsonify({"error": "Offer not found or not authorized"}), 404
    return jsonify({
        "message": "Counter offer sent",
        "counter_offer": {
            "id": counter.id,
            "price": float(counter.price),
            "message": counter.message,
        },
    }), 201
