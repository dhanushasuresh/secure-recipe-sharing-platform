from flask import Blueprint, request, jsonify
from schemas.user_schema import UserCreate, LoginSchema, Token
from utils.db import get_db
from utils.auth import hash_password, verify_password
from models.user_model import user_dict
from flask_jwt_extended import create_access_token
from bson.objectid import ObjectId

bp = Blueprint('auth', __name__, url_prefix='/auth')


@bp.route('/signup', methods=['POST'])
def signup():
    try:
        data = request.get_json()
        user_in = UserCreate(**data)
    except Exception as e:
        return jsonify({"message": "Invalid input", "error": str(e)}), 400

    db = get_db()
    if db.users.find_one({"username": user_in.username}):
        return jsonify({"message": "Username already exists"}), 400
    if db.users.find_one({"email": user_in.email}):
        return jsonify({"message": "Email already exists"}), 400

    hashed = hash_password(user_in.password)
    user = user_dict(user_in.username, user_in.email, hashed)
    res = db.users.insert_one(user)
    if res.inserted_id:
        return jsonify({"message": "User created successfully"}), 201
    return jsonify({"message": "Failed to create user"}), 500


@bp.route('/token', methods=['POST'])
def token():
    try:
        data = request.get_json()
        creds = LoginSchema(**data)
    except Exception as e:
        return jsonify({"message": "Invalid input", "error": str(e)}), 400

    db = get_db()
    user = db.users.find_one({"username": creds.username})
    if not user:
        return jsonify({"message": "Invalid credentials"}), 401

    if not verify_password(creds.password, user.get('hashed_password')):
        return jsonify({"message": "Invalid credentials"}), 401

    access_token = create_access_token(identity=str(user['_id']))
    token_out = Token(access_token=access_token)
    return jsonify(token_out.dict()), 200
