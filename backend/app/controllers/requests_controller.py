from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.middleware.roles import role_required
from app.services.product_request_service import ProductRequestService

bp = Blueprint("requests", __name__)


@bp.route("", methods=["POST"])
@jwt_required()
@role_required("CLIENT")
def create_request():
    user_id = get_jwt_identity()
    data = request.get_json()
    if not data or "title" not in data or "quantity" not in data:
        return jsonify({"error": "Title and quantity are required"}), 400

    req = ProductRequestService.create(user_id, data)
    return jsonify({
        "id": req.id,
        "title": req.title,
        "description": req.description,
        "quantity": req.quantity,
        "status": req.status.value,
        "client_id": req.client_id,
    }), 201


@bp.route("", methods=["GET"])
@jwt_required()
def list_requests():
    user_id = get_jwt_identity()
    from app.models.user import User, UserRole

    user = User.query.get(user_id)
    if user.role == UserRole.SUPPLIER:
        requests = ProductRequestService.get_open()
    elif user.role == UserRole.ADMIN:
        requests = ProductRequestService.get_all()
    else:
        requests = ProductRequestService.get_by_client(user_id)

    return jsonify([
        {
            "id": r.id,
            "title": r.title,
            "description": r.description,
            "quantity": r.quantity,
            "status": r.status.value,
            "client_id": r.client_id,
            "client": {"id": r.client.id, "name": r.client.name} if r.client else None,
            "offers_count": len(r.offers),
            "created_at": r.created_at.isoformat() if r.created_at else None,
        }
        for r in requests
    ])


@bp.route("/<int:request_id>", methods=["GET"])
@jwt_required()
def get_request(request_id):
    req = ProductRequestService.get_by_id(request_id)
    if not req:
        return jsonify({"error": "Request not found"}), 404

    return jsonify({
        "id": req.id,
        "title": req.title,
        "description": req.description,
        "quantity": req.quantity,
        "status": req.status.value,
        "client_id": req.client_id,
        "client": {"id": req.client.id, "name": req.client.name} if req.client else None,
        "offers": [
            {
                "id": o.id,
                "supplier_id": o.supplier_id,
                "supplier": {"id": o.supplier.id, "name": o.supplier.name} if o.supplier else None,
                "price": float(o.price),
                "comments": o.comments,
                "status": o.status.value,
                "counter_offers": [
                    {
                        "id": co.id,
                        "price": float(co.price),
                        "message": co.message,
                        "created_at": co.created_at.isoformat() if co.created_at else None,
                    }
                    for co in o.counter_offers
                ],
                "created_at": o.created_at.isoformat() if o.created_at else None,
            }
            for o in req.offers
        ],
        "created_at": req.created_at.isoformat() if req.created_at else None,
    })


@bp.route("/<int:request_id>", methods=["PUT"])
@jwt_required()
@role_required("CLIENT")
def update_request(request_id):
    user_id = get_jwt_identity()
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400

    req = ProductRequestService.update(request_id, user_id, data)
    if not req:
        return jsonify({"error": "Request not found or not authorized"}), 404

    return jsonify({
        "id": req.id,
        "title": req.title,
        "description": req.description,
        "quantity": req.quantity,
        "status": req.status.value,
    })


@bp.route("/<int:request_id>", methods=["DELETE"])
@jwt_required()
@role_required("CLIENT")
def delete_request(request_id):
    user_id = get_jwt_identity()
    if not ProductRequestService.delete(request_id, user_id):
        return jsonify({"error": "Request not found or not authorized"}), 404
    return jsonify({"message": "Request deleted"}), 200
