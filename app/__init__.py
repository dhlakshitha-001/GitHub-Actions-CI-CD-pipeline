from flask import Flask

from app.routes import api


def create_app():
    """Create and configure the Flask application."""
    app = Flask(__name__)

    app.register_blueprint(api)

    return app