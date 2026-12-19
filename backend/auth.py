# auth.py
from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token
from models import db, User
from datetime import datetime

import os
auth_bp = Blueprint("auth", __name__)
SECRET_KEY = os.environ.get("SECRET_KEY", "change-me-in-production")

admin_user = {
    "username": "admin@123.com",
    "password": generate_password_hash("admin123"),
    "role": "admin"
}

@auth_bp.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()
    email = data.get("email")
    if User.query.filter_by(username=email).first():
        return jsonify({"message": "User already exists"}), 409

    try:
        dob_str = data.get("dob")
        dob_date = datetime.strptime(dob_str, "%Y-%m-%d").date()
    except Exception as e:
        return jsonify({"message": "Invalid date format. Please use YYYY-MM-DD."}), 400

    new_user = User(
        username=email,
        full_name=data.get("full_name"),
        qualification=data.get("qualification"),
        dob=dob_date,
        password=generate_password_hash(data.get("password")),
        role="user"
    )
    db.session.add(new_user)
    db.session.commit()
    return jsonify({"message": "Signup successful"}), 201

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("username")
    password = data.get("password")

    # Admin (hardcoded, not in DB: just for demo/dev)
    if email == admin_user["username"] and check_password_hash(admin_user["password"], password):
        # Give a minimum id -1 and role
        access_token = create_access_token(identity=-1, additional_claims={"role": "admin"})
        return jsonify(token=access_token, role="admin")

    # User from DB
    user = User.query.filter_by(username=email).first()
    if user and check_password_hash(user.password, password):
        access_token = create_access_token(identity=user.id, additional_claims={"role": user.role})
        return jsonify(token=access_token, role=user.role)
    return jsonify({"message": "Invalid credentials"}), 401
