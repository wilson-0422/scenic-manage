import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "scenic-manage-secret-key-2024")
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", "sqlite:///scenic.db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
