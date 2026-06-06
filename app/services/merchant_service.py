from app import db
from app.models.merchant import Merchant


def list_merchants(category=None, status=None, keyword=None):
    query = Merchant.query
    if category:
        query = query.filter_by(category=category)
    if status:
        query = query.filter_by(status=status)
    if keyword:
        query = query.filter(Merchant.name.contains(keyword))
    return query.order_by(Merchant.created_at.desc()).all()


def get_merchant(merchant_id):
    return db.session.get(Merchant, merchant_id)


def create_merchant(data):
    merchant = Merchant(**data)
    db.session.add(merchant)
    db.session.commit()
    return merchant


def update_merchant(merchant_id, data):
    merchant = db.session.get(Merchant, merchant_id)
    if not merchant:
        return None
    for key, value in data.items():
        if hasattr(merchant, key):
            setattr(merchant, key, value)
    db.session.commit()
    return merchant


def delete_merchant(merchant_id):
    merchant = db.session.get(Merchant, merchant_id)
    if merchant:
        db.session.delete(merchant)
        db.session.commit()
    return merchant


def count_merchants_by_status():
    results = db.session.query(
        Merchant.status, db.func.count(Merchant.id)
    ).group_by(Merchant.status).all()
    return {status: count for status, count in results}
