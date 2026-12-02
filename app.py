
from flask import Flask, jsonify
from flask_cors import CORS
from werkzeug.exceptions import HTTPException

from config import Config
from extensions import db
from routes import register_routes

# Import models so SQLAlchemy knows about the tables
from models import Analysis


def create_app():

    app = Flask(__name__)

    # Load configuration
    app.config.from_object(Config)

    # Enable frontend communication
    CORS(app)

    # Initialize database
    db.init_app(app)

    # Register API routes
    register_routes(app)

    # Handle unknown routes
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            "success": False,
            "message": "API endpoint not found."
        }), 404

    # Handle any other HTTP error as clean JSON
    @app.errorhandler(HTTPException)
    def handle_http_exception(error):
        return jsonify({
            "success": False,
            "message": error.description or "Request error.",
            "error_code": error.code
        }), error.code

    # Handle internal server errors
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({
            "success": False,
            "message": "Internal server error."
        }), 500

    # Create database tables
    with app.app_context():
        db.create_all()

    return app


app = create_app()


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
