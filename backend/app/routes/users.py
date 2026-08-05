from flask import Blueprint, request, jsonify, g
from app import db
from app.models import User
from app.middleware.auth import login_required, roles_required

users_bp = Blueprint("users", __name__)


@users_bp.route("/<int:user_id>", methods=["GET"])
@login_required
def get_user(user_id):
    user = User.query.get_or_404(user_id)
    return jsonify(user.to_dict())


@users_bp.route("/<int:user_id>", methods=["PATCH"])
@login_required
def update_user(user_id):
    if g.current_user.id != user_id and g.current_user.role != "finance_admin":
        return jsonify({"error": "forbidden"}), 403

    user = User.query.get_or_404(user_id)
    data = request.get_json(force=True) or {}

    for field in ("full_name", "email", "role", "manager_id"):
        if field in data:
            setattr(user, field, data[field])

    db.session.commit()
    return jsonify(user.to_dict())


@users_bp.route("", methods=["GET"])
@login_required
@roles_required("manager", "finance_admin")
def list_users():
    users = User.query.all()
    return jsonify([u.to_dict() for u in users])
