
import os
from datetime import timedelta

from dotenv import load_dotenv


# Load environment variables
load_dotenv()


APP_ENV = os.getenv(
    "APP_ENV",
    "development"
).lower()


# Secret key
SECRET_KEY = os.getenv("SECRET_KEY")

if not SECRET_KEY:

    if APP_ENV == "production":
        raise RuntimeError(
            "SECRET_KEY must be configured in production."
        )

    SECRET_KEY = "development-only-secret-key"


# Database URL
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://root:password@localhost/dddms"
)


# Normalize MySQL URL
if DATABASE_URL.startswith("mysql://"):

    DATABASE_URL = DATABASE_URL.replace(
        "mysql://",
        "mysql+pymysql://",
        1
    )


class Config:

    SECRET_KEY = SECRET_KEY

    # Session security
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = APP_ENV == "production"

    PERMANENT_SESSION_LIFETIME = timedelta(
        minutes=30
    )

    SESSION_REFRESH_EACH_REQUEST = True

    # Database configuration
    SQLALCHEMY_DATABASE_URI = DATABASE_URL

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True
    }
