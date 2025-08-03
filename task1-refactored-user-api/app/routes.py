from flask import Blueprint, request, jsonify
from .db import get_db_session
from .models import User

user_bp = Blueprint('user_bp', __name__)

@user_bp.route("/", methods=["GET"])
def health():
    return jsonify({"status": "User API is running"}), 200

@user_bp.route("/users", methods=["GET"])
def get_users():
    session = get_db_session()
    users = session.query(User).all()
    return jsonify([{"id": u.id, "name": u.name, "email": u.email} for u in users])