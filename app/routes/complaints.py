from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from app.services.complaint_service import (
    list_complaints, get_complaint, create_complaint, update_complaint, delete_complaint
)

complaints_bp = Blueprint("complaints", __name__)


@complaints_bp.route("/")
@login_required
def list_view():
    complaint_type = request.args.get("complaint_type")
    status = request.args.get("status")
    complaints = list_complaints(complaint_type=complaint_type, status=status)
    return render_template("complaints/list.html", complaints=complaints, complaint_type=complaint_type, status=status)


@complaints_bp.route("/create", methods=["GET", "POST"])
@login_required
def create():
    if request.method == "POST":
        data = {
            "complainant": request.form.get("complainant"),
            "contact_phone": request.form.get("contact_phone"),
            "complaint_type": request.form.get("complaint_type"),
            "content": request.form.get("content"),
            "location": request.form.get("location", ""),
            "status": "待处理",
            "handler": request.form.get("handler", ""),
            "result": request.form.get("result", ""),
        }
        create_complaint(data)
        flash("投诉已登记", "success")
        return redirect(url_for("complaints.list_view"))
    return render_template("complaints/create.html")


@complaints_bp.route("/<int:complaint_id>")
@login_required
def detail(complaint_id):
    complaint = get_complaint(complaint_id)
    if not complaint:
        flash("投诉记录不存在", "danger")
        return redirect(url_for("complaints.list_view"))
    return render_template("complaints/detail.html", complaint=complaint)


@complaints_bp.route("/<int:complaint_id>/handle", methods=["POST"])
@login_required
def handle(complaint_id):
    data = {
        "status": request.form.get("status"),
        "handler": request.form.get("handler"),
        "result": request.form.get("result", ""),
    }
    update_complaint(complaint_id, data)
    flash("投诉处理更新成功", "success")
    return redirect(url_for("complaints.detail", complaint_id=complaint_id))


@complaints_bp.route("/<int:complaint_id>/delete", methods=["POST"])
@login_required
def delete(complaint_id):
    delete_complaint(complaint_id)
    flash("投诉记录已删除", "success")
    return redirect(url_for("complaints.list_view"))
