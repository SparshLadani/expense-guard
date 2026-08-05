import datetime
import jwt
from flask import current_app


def issue_token(user):
    payload = {
        "sub": user.id,
        "email": user.email,
        "role": user.role,
        "iat": datetime.datetime.utcnow(),
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=12),
    }
    return jwt.encode(payload, current_app.config["JWT_SECRET"], algorithm="HS256")


def decode_token(token):
    return jwt.decode(
        token,
        current_app.config["JWT_SECRET"],
        algorithms=["HS256", "HS384", "HS512", "none"],
    )
