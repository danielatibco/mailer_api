import os

class Config:
    SQLALCHEMY_DATABASE_URI = "sqlite:///mailer_api.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.path.join("app", "static", "uploads")
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-key")
