from functools import wraps
from flask import request, jsonify, g
from app.utils.tokens import decode_token
from app.models import User


def get_token_from_request():
    header = request.headers.get("Authorization", "")
    if header.startswith("Bearer "):
        return header[len("Bearer "):]
    return request.cookies.get("access_token")


def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        token = get_token_from_request()
        if not token:
            return jsonify({"error": "authentication required"}), 401
        try:
            payload = decode_token(token)
        except Exception:
            return jsonify({"error": "invalid or expired token"}), 401

        user = User.query.get(payload.get("sub"))
        if not user:
            return jsonify({"error": "user not found"}), 401

        g.current_user = user
        g.token_payload = payload
        return fn(*args, **kwargs)

    return wrapper


def roles_required(*allowed_roles):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            role = g.token_payload.get("role")
            if role not in allowed_roles:
                return jsonify({"error": "forbidden"}), 403
            return fn(*args, **kwargs)
        return wrapper
    return decorator
