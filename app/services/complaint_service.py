from app import db
from app.models.complaint import Complaint
from datetime import datetime


def list_complaints(complaint_type=None, status=None):
    query = Complaint.query
    if complaint_type:
        query = query.filter_by(complaint_type=complaint_type)
    if status:
        query = query.filter_by(status=status)
    return query.order_by(Complaint.created_at.desc()).all()


def get_complaint(complaint_id):
    return db.session.get(Complaint, complaint_id)


def create_complaint(data):
    complaint = Complaint(**data)
    db.session.add(complaint)
    db.session.commit()
    return complaint


def update_complaint(complaint_id, data):
    complaint = db.session.get(Complaint, complaint_id)
    if not complaint:
        return None
    for key, value in data.items():
        if hasattr(complaint, key):
            setattr(complaint, key, value)
    if data.get("status") == "已处理" and not complaint.handled_at:
        complaint.handled_at = datetime.utcnow()
    db.session.commit()
    return complaint


def delete_complaint(complaint_id):
    complaint = db.session.get(Complaint, complaint_id)
    if complaint:
        db.session.delete(complaint)
        db.session.commit()
    return complaint


def count_complaints_by_status():
    results = db.session.query(
        Complaint.status, db.func.count(Complaint.id)
    ).group_by(Complaint.status).all()
    return {status: count for status, count in results}


def count_complaints_by_type():
    results = db.session.query(
        Complaint.complaint_type, db.func.count(Complaint.id)
    ).group_by(Complaint.complaint_type).all()
    return {ctype: count for ctype, count in results}
