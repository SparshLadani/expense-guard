from flask import Blueprint, request, jsonify, g
from werkzeug.security import generate_password_hash, check_password_hash
from app import db
from app.models import User, AuditLog
from app.utils.tokens import issue_token
from app.middleware.auth import login_required

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json(force=True) or {}
    email = data.get("email", "").strip().lower()
    password = data.get("password", "")
    full_name = data.get("full_name", "")

    if not email or not password or not full_name:
        return jsonify({"error": "email, password, full_name are required"}), 400

    if User.query.filter_by(email=email).first():
        return jsonify({"error": "an account with this email already exists"}), 409

    user = User(
        email=email,
        password_hash=generate_password_hash(password),
        full_name=full_name,
        role=data.get("role", "employee"),
        manager_id=data.get("manager_id"),
    )
    db.session.add(user)
    db.session.commit()

    db.session.add(AuditLog(actor_id=user.id, action="register", target=f"user:{user.id}"))
    db.session.commit()

    token = issue_token(user)
    return jsonify({"token": token, "user": user.to_dict()}), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(force=True) or {}
    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    user = User.query.filter_by(email=email).first()
    if not user or not check_password_hash(user.password_hash, password):
        return jsonify({"error": "invalid email or password"}), 401

    token = issue_token(user)
    db.session.add(AuditLog(actor_id=user.id, action="login", target=f"user:{user.id}"))
    db.session.commit()

    return jsonify({"token": token, "user": user.to_dict()})


@auth_bp.route("/me", methods=["GET"])
@login_required
def me():
    return jsonify(g.current_user.to_dict())
