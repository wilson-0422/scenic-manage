from app import db
from app.models.event import Event


def list_events(event_type=None, status=None):
    query = Event.query
    if event_type:
        query = query.filter_by(event_type=event_type)
    if status:
        query = query.filter_by(status=status)
    return query.order_by(Event.start_date.desc()).all()


def get_event(event_id):
    return db.session.get(Event, event_id)


def create_event(data):
    event = Event(**data)
    db.session.add(event)
    db.session.commit()
    return event


def update_event(event_id, data):
    event = db.session.get(Event, event_id)
    if not event:
        return None
    for key, value in data.items():
        if hasattr(event, key):
            setattr(event, key, value)
    db.session.commit()
    return event


def delete_event(event_id):
    event = db.session.get(Event, event_id)
    if event:
        db.session.delete(event)
        db.session.commit()
    return event


def count_events_by_status():
    results = db.session.query(
        Event.status, db.func.count(Event.id)
    ).group_by(Event.status).all()
    return {status: count for status, count in results}


def get_upcoming_events(limit=5):
    from datetime import date
    return Event.query.filter(
        Event.start_date >= date.today(),
        Event.status.in_(["筹备中", "进行中"]),
    ).order_by(Event.start_date).limit(limit).all()
