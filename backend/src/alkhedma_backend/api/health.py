"""Operational health endpoint, kept separate from capability APIs."""

from flask import Blueprint, jsonify


health_blueprint = Blueprint("health", __name__)


@health_blueprint.get("/health")
def health_check():
    """Report process readiness without exposing configuration or dependencies."""
    return jsonify(status="ok"), 200
