from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from app.services.ticket_service import (
    list_tickets, create_ticket, get_ticket_stats, get_daily_revenue, get_channel_stats
)
from datetime import datetime

tickets_bp = Blueprint("tickets", __name__)


@tickets_bp.route("/")
@login_required
def list_view():
    ticket_type = request.args.get("ticket_type")
    start_date = request.args.get("start_date")
    end_date = request.args.get("end_date")
    if start_date:
        start_date = datetime.strptime(start_date, "%Y-%m-%d").date()
    if end_date:
        end_date = datetime.strptime(end_date, "%Y-%m-%d").date()
    tickets = list_tickets(ticket_type=ticket_type, start_date=start_date, end_date=end_date)
    return render_template("tickets/list.html", tickets=tickets, ticket_type=ticket_type, start_date=start_date, end_date=end_date)


@tickets_bp.route("/create", methods=["POST"])
@login_required
def create():
    data = {
        "ticket_type": request.form.get("ticket_type"),
        "category": request.form.get("category"),
        "price": float(request.form.get("price")),
        "quantity": int(request.form.get("quantity")),
        "sold": int(request.form.get("sold", 0)),
        "sale_date": datetime.strptime(request.form.get("sale_date"), "%Y-%m-%d").date(),
        "channel": request.form.get("channel", "窗口"),
    }
    create_ticket(data)
    flash("票务记录创建成功", "success")
    return redirect(url_for("tickets.list_view"))


@tickets_bp.route("/stats")
@login_required
def stats():
    start_date = request.args.get("start_date")
    end_date = request.args.get("end_date")
    if start_date:
        start_date = datetime.strptime(start_date, "%Y-%m-%d").date()
    if end_date:
        end_date = datetime.strptime(end_date, "%Y-%m-%d").date()
    ticket_stats = get_ticket_stats(start_date=start_date, end_date=end_date)
    daily_revenue = get_daily_revenue(30)
    channel_stats = get_channel_stats()
    return render_template(
        "tickets/stats.html",
        ticket_stats=ticket_stats,
        daily_revenue=daily_revenue,
        channel_stats=channel_stats,
        start_date=start_date,
        end_date=end_date,
    )
