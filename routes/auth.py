from flask import Blueprint, request, jsonify, current_app
import jwt
import datetime

auth_bp = Blueprint("auth", __name__)

USERS = {
    "admin": "password123"
}


@auth_bp.route("/login", methods=["POST"])
def login():
    """
    POST /login
    Body: { "username": "admin", "password": "password123" }
    Returns a Bearer token valid for 10 minutes.
    """
    data = request.get_json()

    if not data or not data.get("username") or not data.get("password"):
        return jsonify({"error": "Username and password are required"}), 400

    username = data["username"]
    password = data["password"]

    if USERS.get(username) != password:
        return jsonify({"error": "Invalid credentials"}), 401

    payload = {
        "sub": username,
        "iat": datetime.datetime.utcnow(),
        "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=10),
    }

    token = jwt.encode(payload, current_app.config["SECRET_KEY"], algorithm="HS256")

    return jsonify({
        "access_token": token,
        "token_type": "bearer",
        "expires_in": 600  # seconds
    }), 200
