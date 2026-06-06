from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from app.services.event_service import list_events, get_event, create_event, update_event, delete_event
from datetime import datetime

events_bp = Blueprint("events", __name__)


@events_bp.route("/")
@login_required
def list_view():
    event_type = request.args.get("event_type")
    status = request.args.get("status")
    events = list_events(event_type=event_type, status=status)
    return render_template("events/list.html", events=events, event_type=event_type, status=status)


@events_bp.route("/<int:event_id>")
@login_required
def detail(event_id):
    event = get_event(event_id)
    if not event:
        flash("活动不存在", "danger")
        return redirect(url_for("events.list_view"))
    return render_template("events/detail.html", event=event)


@events_bp.route("/create", methods=["GET", "POST"])
@login_required
def create():
    if request.method == "POST":
        data = {
            "name": request.form.get("name"),
            "event_type": request.form.get("event_type"),
            "location": request.form.get("location"),
            "start_date": datetime.strptime(request.form.get("start_date"), "%Y-%m-%d").date(),
            "end_date": datetime.strptime(request.form.get("end_date"), "%Y-%m-%d").date(),
            "budget": float(request.form.get("budget", 0)),
            "actual_cost": float(request.form.get("actual_cost", 0)),
            "status": request.form.get("status", "筹备中"),
            "responsible_person": request.form.get("responsible_person"),
            "description": request.form.get("description", ""),
        }
        create_event(data)
        flash("活动创建成功", "success")
        return redirect(url_for("events.list_view"))
    return render_template("events/create.html")


@events_bp.route("/<int:event_id>/update", methods=["POST"])
@login_required
def update(event_id):
    data = {
        "name": request.form.get("name"),
        "event_type": request.form.get("event_type"),
        "location": request.form.get("location"),
        "start_date": datetime.strptime(request.form.get("start_date"), "%Y-%m-%d").date(),
        "end_date": datetime.strptime(request.form.get("end_date"), "%Y-%m-%d").date(),
        "budget": float(request.form.get("budget", 0)),
        "actual_cost": float(request.form.get("actual_cost", 0)),
        "status": request.form.get("status"),
        "responsible_person": request.form.get("responsible_person"),
        "description": request.form.get("description", ""),
    }
    update_event(event_id, data)
    flash("活动更新成功", "success")
    return redirect(url_for("events.detail", event_id=event_id))


@events_bp.route("/<int:event_id>/delete", methods=["POST"])
@login_required
def delete(event_id):
    delete_event(event_id)
    flash("活动已删除", "success")
    return redirect(url_for("events.list_view"))
