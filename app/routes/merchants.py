from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from app.services.merchant_service import (
    list_merchants, get_merchant, create_merchant, update_merchant, delete_merchant
)
from datetime import datetime

merchants_bp = Blueprint("merchants", __name__)


@merchants_bp.route("/")
@login_required
def list_view():
    category = request.args.get("category")
    status = request.args.get("status")
    keyword = request.args.get("keyword")
    merchants = list_merchants(category=category, status=status, keyword=keyword)
    return render_template("merchants/list.html", merchants=merchants, category=category, status=status, keyword=keyword)


@merchants_bp.route("/<int:merchant_id>")
@login_required
def detail(merchant_id):
    merchant = get_merchant(merchant_id)
    if not merchant:
        flash("商户不存在", "danger")
        return redirect(url_for("merchants.list_view"))
    return render_template("merchants/detail.html", merchant=merchant)


@merchants_bp.route("/create", methods=["GET", "POST"])
@login_required
def create():
    if request.method == "POST":
        data = {
            "name": request.form.get("name"),
            "category": request.form.get("category"),
            "contact_person": request.form.get("contact_person"),
            "contact_phone": request.form.get("contact_phone"),
            "location": request.form.get("location"),
            "status": request.form.get("status", "运营中"),
            "contract_start": datetime.strptime(request.form.get("contract_start"), "%Y-%m-%d").date(),
            "contract_end": datetime.strptime(request.form.get("contract_end"), "%Y-%m-%d").date(),
            "monthly_rent": float(request.form.get("monthly_rent", 0)),
            "description": request.form.get("description", ""),
        }
        create_merchant(data)
        flash("商户创建成功", "success")
        return redirect(url_for("merchants.list_view"))
    return render_template("merchants/create.html")


@merchants_bp.route("/<int:merchant_id>/edit", methods=["GET", "POST"])
@login_required
def edit(merchant_id):
    merchant = get_merchant(merchant_id)
    if not merchant:
        flash("商户不存在", "danger")
        return redirect(url_for("merchants.list_view"))
    if request.method == "POST":
        data = {
            "name": request.form.get("name"),
            "category": request.form.get("category"),
            "contact_person": request.form.get("contact_person"),
            "contact_phone": request.form.get("contact_phone"),
            "location": request.form.get("location"),
            "status": request.form.get("status"),
            "contract_start": datetime.strptime(request.form.get("contract_start"), "%Y-%m-%d").date(),
            "contract_end": datetime.strptime(request.form.get("contract_end"), "%Y-%m-%d").date(),
            "monthly_rent": float(request.form.get("monthly_rent", 0)),
            "description": request.form.get("description", ""),
        }
        update_merchant(merchant_id, data)
        flash("商户更新成功", "success")
        return redirect(url_for("merchants.detail", merchant_id=merchant_id))
    return render_template("merchants/edit.html", merchant=merchant)


@merchants_bp.route("/<int:merchant_id>/delete", methods=["POST"])
@login_required
def delete(merchant_id):
    delete_merchant(merchant_id)
    flash("商户已删除", "success")
    return redirect(url_for("merchants.list_view"))
