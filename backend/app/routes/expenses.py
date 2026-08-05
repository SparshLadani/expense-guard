import os
from flask import Blueprint, request, jsonify, g, send_from_directory, current_app
from app import db
from app.models import Expense, Comment, User, AuditLog
from app.middleware.auth import login_required, roles_required
from app.utils.uploads import save_receipt

expenses_bp = Blueprint("expenses", __name__)


@expenses_bp.route("", methods=["POST"])
@login_required
def submit_expense():
    amount = request.form.get("amount_cents", type=int)
    category = request.form.get("category")
    description = request.form.get("description", "")

    if not amount or not category:
        return jsonify({"error": "amount_cents and category are required"}), 400

    expense = Expense(
        user_id=g.current_user.id,
        amount_cents=amount,
        category=category,
        description=description,
    )

    if "receipt" in request.files and request.files["receipt"].filename:
        expense.receipt_path = save_receipt(request.files["receipt"])

    db.session.add(expense)
    db.session.commit()

    db.session.add(AuditLog(actor_id=g.current_user.id, action="submit_expense", target=f"expense:{expense.id}"))
    db.session.commit()

    return jsonify(expense.to_dict()), 201


@expenses_bp.route("", methods=["GET"])
@login_required
def list_expenses():
    # Employees see their own; managers/finance see their team's / all pending
    role = g.current_user.role
    if role == "employee":
        expenses = Expense.query.filter_by(user_id=g.current_user.id).order_by(Expense.created_at.desc()).all()
    elif role == "manager":
        team_ids = [u.id for u in User.query.filter_by(manager_id=g.current_user.id).all()]
        expenses = Expense.query.filter(Expense.user_id.in_(team_ids)).order_by(Expense.created_at.desc()).all()
    else:
        expenses = Expense.query.order_by(Expense.created_at.desc()).all()

    return jsonify([e.to_dict() for e in expenses])


@expenses_bp.route("/<int:expense_id>", methods=["GET"])
@login_required
def get_expense(expense_id):
    expense = Expense.query.get_or_404(expense_id)
    return jsonify(expense.to_dict())


@expenses_bp.route("/<int:expense_id>/receipt", methods=["GET"])
@login_required
def get_receipt(expense_id):
    expense = Expense.query.get_or_404(expense_id)
    if not expense.receipt_path:
        return jsonify({"error": "no receipt attached"}), 404
    return send_from_directory(current_app.config["UPLOAD_FOLDER"], expense.receipt_path)


@expenses_bp.route("/<int:expense_id>/review", methods=["POST"])
@login_required
@roles_required("manager", "finance_admin")
def review_expense(expense_id):
    expense = Expense.query.get_or_404(expense_id)
    data = request.get_json(force=True) or {}
    decision = data.get("decision")  # "approved" or "rejected"

    if decision not in ("approved", "rejected"):
        return jsonify({"error": "decision must be 'approved' or 'rejected'"}), 400

    expense.status = decision
    expense.reviewed_by = g.current_user.id
    db.session.commit()

    db.session.add(AuditLog(
        actor_id=g.current_user.id,
        action=f"review_expense:{decision}",
        target=f"expense:{expense.id}",
    ))
    db.session.commit()

    return jsonify(expense.to_dict())


@expenses_bp.route("/<int:expense_id>/comments", methods=["POST"])
@login_required
def add_comment(expense_id):
    expense = Expense.query.get_or_404(expense_id)
    data = request.get_json(force=True) or {}
    body = data.get("body", "").strip()
    if not body:
        return jsonify({"error": "comment body is required"}), 400

    comment = Comment(expense_id=expense.id, author_id=g.current_user.id, body=body)
    db.session.add(comment)
    db.session.commit()

    return jsonify({"id": comment.id, "body": comment.body}), 201
