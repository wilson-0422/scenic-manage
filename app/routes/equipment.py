from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from app.services.equipment_service import (
    list_equipment, get_equipment, create_equipment, update_equipment,
    list_schedules, get_schedule, create_schedule, update_schedule, delete_schedule
)
from datetime import datetime

equipment_bp = Blueprint("equipment", __name__)


@equipment_bp.route("/")
@login_required
def list_view():
    status = request.args.get("status")
    equipment_type = request.args.get("equipment_type")
    equipment_list = list_equipment(status=status, equipment_type=equipment_type)
    return render_template("equipment/list.html", equipment_list=equipment_list, status=status, equipment_type=equipment_type)


@equipment_bp.route("/<int:equipment_id>")
@login_required
def detail(equipment_id):
    equipment = get_equipment(equipment_id)
    if not equipment:
        flash("设备不存在", "danger")
        return redirect(url_for("equipment.list_view"))
    schedules = list_schedules(equipment_id=equipment_id)
    return render_template("equipment/detail.html", equipment=equipment, schedules=schedules)


@equipment_bp.route("/schedule", methods=["GET", "POST"])
@login_required
def schedule():
    if request.method == "POST":
        data = {
            "equipment_id": int(request.form.get("equipment_id")),
            "schedule_date": datetime.strptime(request.form.get("schedule_date"), "%Y-%m-%d").date(),
            "start_time": datetime.strptime(request.form.get("start_time"), "%H:%M").time(),
            "end_time": datetime.strptime(request.form.get("end_time"), "%H:%M").time(),
            "operator": request.form.get("operator"),
            "status": request.form.get("status", "待执行"),
            "remarks": request.form.get("remarks", ""),
        }
        create_schedule(data)
        flash("排班创建成功", "success")
        return redirect(url_for("equipment.schedule"))
    equipment_list = list_equipment()
    filter_date = request.args.get("date")
    if filter_date:
        filter_date = datetime.strptime(filter_date, "%Y-%m-%d").date()
    schedules = list_schedules(schedule_date=filter_date)
    return render_template("equipment/schedule.html", equipment_list=equipment_list, schedules=schedules, filter_date=filter_date)


@equipment_bp.route("/schedule/<int:schedule_id>/update", methods=["POST"])
@login_required
def update_schedule_status(schedule_id):
    status = request.form.get("status")
    update_schedule(schedule_id, {"status": status})
    flash("排班状态更新成功", "success")
    return redirect(url_for("equipment.schedule"))


@equipment_bp.route("/schedule/<int:schedule_id>/delete", methods=["POST"])
@login_required
def delete_schedule_view(schedule_id):
    delete_schedule(schedule_id)
    flash("排班已删除", "success")
    return redirect(url_for("equipment.schedule"))
