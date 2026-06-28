from flask import Blueprint, request, jsonify
from flask_jwt_extended import (
    create_access_token,
    jwt_required,
    get_jwt_identity
)

from database.db import db
from models.user import User
from extensions.bcrypt import bcrypt

auth_bp = Blueprint("auth", __name__)


# -------------------- Register API --------------------
@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    # Check if email already exists
    existing_user = User.query.filter_by(email=data["email"]).first()

    if existing_user:
        return jsonify({"message": "Email already exists!"}), 400

    # Hash the password
    hashed_password = bcrypt.generate_password_hash(
        data["password"]
    ).decode("utf-8")

    # Create new user
    new_user = User(
        full_name=data["full_name"],
        email=data["email"],
        password=hashed_password
    )

    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "User registered successfully!"}), 201


# -------------------- Login API --------------------
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    user = User.query.filter_by(email=data["email"]).first()

    if not user:
        return jsonify({"message": "User not found!"}), 404

    # Verify password
    if bcrypt.check_password_hash(user.password, data["password"]):

        access_token = create_access_token(identity=str(user.id))

        return jsonify({
            "message": "Login successful!",
            "access_token": access_token,
            "user": {
                "id": user.id,
                "full_name": user.full_name,
                "email": user.email
            }
        }), 200

    return jsonify({"message": "Invalid password!"}), 401


# -------------------- Profile API --------------------
@auth_bp.route("/profile", methods=["GET"])
@jwt_required()
def profile():

    user_id = get_jwt_identity()

    user = User.query.get(user_id)

    if not user:
        return jsonify({"message": "User not found!"}), 404

    return jsonify({
        "id": user.id,
        "full_name": user.full_name,
        "email": user.email
    }), 200