from app import db
from datetime import datetime


class Equipment(db.Model):
    __tablename__ = "equipment"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    equipment_type = db.Column(db.String(50), nullable=False)
    location = db.Column(db.String(200), nullable=False)
    capacity = db.Column(db.Integer, default=0)
    status = db.Column(db.String(20), default="正常")
    daily_check = db.Column(db.String(20), default="未检")
    last_maintenance = db.Column(db.Date)
    description = db.Column(db.Text, default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class EquipmentSchedule(db.Model):
    __tablename__ = "equipment_schedules"

    id = db.Column(db.Integer, primary_key=True)
    equipment_id = db.Column(db.Integer, db.ForeignKey("equipment.id"), nullable=False)
    schedule_date = db.Column(db.Date, nullable=False)
    start_time = db.Column(db.Time, nullable=False)
    end_time = db.Column(db.Time, nullable=False)
    operator = db.Column(db.String(80), nullable=False)
    status = db.Column(db.String(20), default="待执行")
    remarks = db.Column(db.Text, default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    equipment = db.relationship("Equipment", backref=db.backref("schedules", lazy=True))
