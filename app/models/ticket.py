from app import db
from datetime import datetime


class Ticket(db.Model):
    __tablename__ = "tickets"

    id = db.Column(db.Integer, primary_key=True)
    ticket_type = db.Column(db.String(50), nullable=False)
    category = db.Column(db.String(20), nullable=False)
    price = db.Column(db.Float, nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    sold = db.Column(db.Integer, default=0)
    sale_date = db.Column(db.Date, nullable=False)
    channel = db.Column(db.String(50), default="窗口")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
