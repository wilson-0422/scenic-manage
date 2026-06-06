from app import db
from app.models.equipment import Equipment, EquipmentSchedule
from datetime import date


def list_equipment(status=None, equipment_type=None):
    query = Equipment.query
    if status:
        query = query.filter_by(status=status)
    if equipment_type:
        query = query.filter_by(equipment_type=equipment_type)
    return query.order_by(Equipment.created_at.desc()).all()


def get_equipment(equipment_id):
    return db.session.get(Equipment, equipment_id)


def create_equipment(data):
    equipment = Equipment(**data)
    db.session.add(equipment)
    db.session.commit()
    return equipment


def update_equipment(equipment_id, data):
    equipment = db.session.get(Equipment, equipment_id)
    if not equipment:
        return None
    for key, value in data.items():
        if hasattr(equipment, key):
            setattr(equipment, key, value)
    db.session.commit()
    return equipment


def delete_equipment(equipment_id):
    equipment = db.session.get(Equipment, equipment_id)
    if equipment:
        db.session.delete(equipment)
        db.session.commit()
    return equipment


def list_schedules(equipment_id=None, schedule_date=None):
    query = EquipmentSchedule.query
    if equipment_id:
        query = query.filter_by(equipment_id=equipment_id)
    if schedule_date:
        query = query.filter_by(schedule_date=schedule_date)
    return query.order_by(EquipmentSchedule.schedule_date.desc(), EquipmentSchedule.start_time).all()


def get_schedule(schedule_id):
    return db.session.get(EquipmentSchedule, schedule_id)


def create_schedule(data):
    schedule = EquipmentSchedule(**data)
    db.session.add(schedule)
    db.session.commit()
    return schedule


def update_schedule(schedule_id, data):
    schedule = db.session.get(EquipmentSchedule, schedule_id)
    if not schedule:
        return None
    for key, value in data.items():
        if hasattr(schedule, key):
            setattr(schedule, key, value)
    db.session.commit()
    return schedule


def delete_schedule(schedule_id):
    schedule = db.session.get(EquipmentSchedule, schedule_id)
    if schedule:
        db.session.delete(schedule)
        db.session.commit()
    return schedule


def get_today_schedules():
    return EquipmentSchedule.query.filter_by(schedule_date=date.today()).all()
