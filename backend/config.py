import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "super-secret-key")
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY", "jwt-secret-key")
    MONGO_URI = os.environ.get("MONGO_URI", "mongodb://localhost:27017/recipe_app")
    JWT_ACCESS_TOKEN_EXPIRES = int(os.environ.get("JWT_ACCESS_EXPIRES_SECONDS", 3600))
