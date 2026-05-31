from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from config import Config
from utils.db import init_db
from routes.auth_routes import bp as auth_bp
from routes.recipe_routes import bp as recipes_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app)
    JWTManager(app)
    # initialize DB
    init_db()

    # register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(recipes_bp)

    @app.errorhandler(400)
    def bad_request(e):
        return jsonify({"message": "Bad Request"}), 400

    @app.errorhandler(401)
    def unauthorized(e):
        return jsonify({"message": "Unauthorized"}), 401

    @app.errorhandler(403)
    def forbidden(e):
        return jsonify({"message": "Forbidden"}), 403

    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"message": "Not Found"}), 404

    @app.errorhandler(500)
    def server_error(e):
        return jsonify({"message": "Server Error"}), 500

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)
