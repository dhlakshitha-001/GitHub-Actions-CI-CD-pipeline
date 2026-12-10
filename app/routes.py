from flask import Blueprint, jsonify

api = Blueprint("api", __name__)


@api.get("/")
def index():
    """Return the API welcome message."""
    return jsonify(
        {
            "message": "Welcome to the GitHub Actions CI/CD Demo API",
            "status": "success",
        }
    ), 200


@api.get("/health")
def health_check():
    """Return the application health status."""
    return jsonify(
        {
            "service": "ci-cd-demo-api",
            "status": "healthy",
        }
    ), 200


@api.get("/api/v1/info")
def application_info():
    """Return information about the application."""
    return jsonify(
        {
            "application": "GitHub Actions CI/CD Pipeline Demo",
            "description": "A Flask REST API for demonstrating CI/CD automation.",
            "version": "1.1.0",
            "technology": "Python Flask",
        }
    ), 200