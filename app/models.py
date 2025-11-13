#models.py
from app import db
from datetime import datetime


class HostedImage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(255), nullable=False)
    public_url = db.Column(db.String(512), nullable=False)
    delete_token = db.Column(db.String(255), nullable=False, unique=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class UnsubscribeLog(db.Model):
    __tablename__ = "unsubscribe_logs"

    id = db.Column(db.Integer, primary_key=True)
    token = db.Column(db.String(255), nullable=False, unique=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
