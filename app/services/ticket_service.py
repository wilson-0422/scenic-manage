from app import db
from app.models.ticket import Ticket
from sqlalchemy import func
from datetime import datetime, timedelta


def list_tickets(ticket_type=None, start_date=None, end_date=None):
    query = Ticket.query
    if ticket_type:
        query = query.filter_by(ticket_type=ticket_type)
    if start_date:
        query = query.filter(Ticket.sale_date >= start_date)
    if end_date:
        query = query.filter(Ticket.sale_date <= end_date)
    return query.order_by(Ticket.sale_date.desc()).all()


def get_ticket(ticket_id):
    return db.session.get(Ticket, ticket_id)


def create_ticket(data):
    ticket = Ticket(**data)
    db.session.add(ticket)
    db.session.commit()
    return ticket


def update_ticket(ticket_id, data):
    ticket = db.session.get(Ticket, ticket_id)
    if not ticket:
        return None
    for key, value in data.items():
        if hasattr(ticket, key):
            setattr(ticket, key, value)
    db.session.commit()
    return ticket


def delete_ticket(ticket_id):
    ticket = db.session.get(Ticket, ticket_id)
    if ticket:
        db.session.delete(ticket)
        db.session.commit()
    return ticket


def get_ticket_stats(start_date=None, end_date=None):
    query = db.session.query(
        Ticket.ticket_type,
        Ticket.category,
        func.sum(Ticket.sold).label("total_sold"),
        func.sum(Ticket.sold * Ticket.price).label("total_revenue"),
        func.sum(Ticket.quantity).label("total_quantity"),
    ).group_by(Ticket.ticket_type, Ticket.category)

    if start_date:
        query = query.filter(Ticket.sale_date >= start_date)
    if end_date:
        query = query.filter(Ticket.sale_date <= end_date)

    return query.all()


def get_daily_revenue(days=30):
    end = datetime.utcnow().date()
    start = end - timedelta(days=days)
    results = db.session.query(
        Ticket.sale_date,
        func.sum(Ticket.sold * Ticket.price).label("revenue"),
        func.sum(Ticket.sold).label("total_sold"),
    ).filter(
        Ticket.sale_date >= start,
        Ticket.sale_date <= end,
    ).group_by(Ticket.sale_date).order_by(Ticket.sale_date).all()
    return results


def get_channel_stats():
    results = db.session.query(
        Ticket.channel,
        func.sum(Ticket.sold).label("total_sold"),
        func.sum(Ticket.sold * Ticket.price).label("total_revenue"),
    ).group_by(Ticket.channel).all()
    return results
