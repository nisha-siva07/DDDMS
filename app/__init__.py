
from flask import Flask, render_template

from config import Config
from app.extensions import db
from app.routes import register_routes
from app import models


def create_app():

    app = Flask(__name__)

    # Load application configuration
    app.config.from_object(Config)

    # Initialize database
    db.init_app(app)

    # Register application routes
    register_routes(app)

    # Homepage
    @app.route("/")
    def home():
        return render_template("index.html")

    # Health check
    @app.route("/health")
    def health():
        return {
            "status": "success",
            "application": "DDDMS"
        }, 200

    return app
