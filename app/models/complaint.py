from app import db
from datetime import datetime


class Complaint(db.Model):
    __tablename__ = "complaints"

    id = db.Column(db.Integer, primary_key=True)
    complainant = db.Column(db.String(80), nullable=False)
    contact_phone = db.Column(db.String(20), nullable=False)
    complaint_type = db.Column(db.String(50), nullable=False)
    content = db.Column(db.Text, nullable=False)
    location = db.Column(db.String(200), default="")
    status = db.Column(db.String(20), default="待处理")
    handler = db.Column(db.String(80), default="")
    result = db.Column(db.Text, default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    handled_at = db.Column(db.DateTime)
