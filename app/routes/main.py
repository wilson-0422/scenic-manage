from flask import Blueprint, render_template
from flask_login import login_required
from app.services.merchant_service import count_merchants_by_status, list_merchants
from app.services.equipment_service import list_equipment, get_today_schedules
from app.services.ticket_service import get_daily_revenue, get_channel_stats
from app.services.event_service import count_events_by_status, get_upcoming_events
from app.services.complaint_service import count_complaints_by_status, count_complaints_by_type
from app.models.merchant import Merchant
from app.models.ticket import Ticket
from app.models.complaint import Complaint
from sqlalchemy import func

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
@login_required
def index():
    return render_template("index.html")


@main_bp.route("/dashboard")
@login_required
def dashboard():
    merchant_status = count_merchants_by_status()
    event_status = count_events_by_status()
    complaint_status = count_complaints_by_status()
    complaint_type = count_complaints_by_type()
    today_schedules = get_today_schedules()
    upcoming_events = get_upcoming_events()
    daily_revenue = get_daily_revenue(7)
    channel_stats = get_channel_stats()
    total_merchants = Merchant.query.count()
    total_equipment = list_equipment()
    total_complaints = Complaint.query.count()
    total_tickets_sold = db.session.query(func.sum(Ticket.sold)).scalar() or 0
    total_revenue = db.session.query(func.sum(Ticket.sold * Ticket.price)).scalar() or 0

    return render_template(
        "dashboard/overview.html",
        merchant_status=merchant_status,
        event_status=event_status,
        complaint_status=complaint_status,
        complaint_type=complaint_type,
        today_schedules=today_schedules,
        upcoming_events=upcoming_events,
        daily_revenue=daily_revenue,
        channel_stats=channel_stats,
        total_merchants=total_merchants,
        total_equipment=len(total_equipment),
        total_complaints=total_complaints,
        total_tickets_sold=total_tickets_sold,
        total_revenue=total_revenue,
    )


from app import db
