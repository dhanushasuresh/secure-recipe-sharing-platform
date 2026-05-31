from passlib.context import CryptContext
from flask_jwt_extended import get_jwt_identity
from utils.db import get_db, obj_id

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(password: str, hashed: str) -> bool:
    return pwd_context.verify(password, hashed)

def get_current_user():
    identity = get_jwt_identity()
    if not identity:
        return None
    db = get_db()
    user = db.users.find_one({"_id": obj_id(identity)})
    return user
