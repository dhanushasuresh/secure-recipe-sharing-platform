from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from schemas.recipe_schema import RecipeCreate, RecipeResponse
from utils.db import get_db, obj_id
from utils.auth import get_current_user
from models.recipe_model import recipe_dict
import requests

bp = Blueprint('recipes', __name__, url_prefix='/recipes')
THEMEAL_URL = "https://www.themealdb.com/api/json/v1/1/search.php?s={}"
FALLBACK_IMG = "https://via.placeholder.com/400x300"


def fetch_image_for_title(title: str) -> str:
    try:
        r = requests.get(THEMEAL_URL.format(requests.utils.requote_uri(title)), timeout=5)
        r.raise_for_status()
        data = r.json()
        meals = data.get('meals')
        if meals and len(meals) > 0:
            thumb = meals[0].get('strMealThumb')
            return thumb or FALLBACK_IMG
    except Exception:
        return FALLBACK_IMG
    return FALLBACK_IMG


@bp.route('', methods=['POST'])
@jwt_required()
def create_recipe():
    try:
        data = request.get_json()
        payload = RecipeCreate(**data)
    except Exception as e:
        return jsonify({"message": "Invalid input", "error": str(e)}), 400

    user = get_current_user()
    if not user:
        return jsonify({"message": "Unauthorized"}), 401

    db = get_db()
    rec = recipe_dict(payload.title, payload.ingredients, payload.instructions, str(user['_id']))
    res = db.recipes.insert_one(rec)
    if res.inserted_id:
        return jsonify({"message": "Recipe created", "id": str(res.inserted_id)}), 201
    return jsonify({"message": "Failed to create recipe"}), 500


@bp.route('', methods=['GET'])
def list_recipes():
    db = get_db()
    out = []
    for r in db.recipes.find():
        img = fetch_image_for_title(r.get('title', ''))
        out.append({
            "id": str(r.get('_id')),
            "title": r.get('title'),
            "ingredients": r.get('ingredients', []),
            "instructions": r.get('instructions'),
            "owner_id": r.get('owner_id'),
            "image_url": img,
        })
    return jsonify(out), 200


@bp.route('/<string:recipe_id>', methods=['GET'])
def get_recipe(recipe_id):
    db = get_db()
    rid = obj_id(recipe_id)
    if rid is None:
        return jsonify({"message": "Invalid id"}), 400
    r = db.recipes.find_one({"_id": rid})
    if not r:
        return jsonify({"message": "Not found"}), 404
    img = fetch_image_for_title(r.get('title', ''))
    out = {
        "id": str(r.get('_id')),
        "title": r.get('title'),
        "ingredients": r.get('ingredients', []),
        "instructions": r.get('instructions'),
        "owner_id": r.get('owner_id'),
        "image_url": img,
    }
    return jsonify(out), 200


@bp.route('/<string:recipe_id>', methods=['PUT'])
@jwt_required()
def update_recipe(recipe_id):
    db = get_db()
    rid = obj_id(recipe_id)
    if rid is None:
        return jsonify({"message": "Invalid id"}), 400
    r = db.recipes.find_one({"_id": rid})
    if not r:
        return jsonify({"message": "Not found"}), 404

    user = get_current_user()
    if not user:
        return jsonify({"message": "Unauthorized"}), 401
    if str(r.get('owner_id')) != str(user.get('_id')):
        return jsonify({"message": "Forbidden"}), 403

    try:
        data = request.get_json()
        payload = RecipeCreate(**data)
    except Exception as e:
        return jsonify({"message": "Invalid input", "error": str(e)}), 400

    update_doc = {
        "$set": {
            "title": payload.title,
            "ingredients": payload.ingredients,
            "instructions": payload.instructions,
        }
    }
    db.recipes.update_one({"_id": rid}, update_doc)
    return jsonify({"message": "Recipe updated"}), 200
