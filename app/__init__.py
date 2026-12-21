
from flask import Flask, render_template

from config import Config
from app.extensions import db


def create_app():

    app = Flask(__name__)

    # Load configuration
    app.config.from_object(Config)

    # Initialize database
    db.init_app(app)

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
