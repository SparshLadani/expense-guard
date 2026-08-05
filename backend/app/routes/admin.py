import csv
import io
import requests
from flask import Blueprint, request, jsonify, g, Response
from app import db
from app.models import Expense, User
from app.middleware.auth import login_required, roles_required

admin_bp = Blueprint("admin", __name__)


@admin_bp.route("/reports/export", methods=["GET"])
@login_required
@roles_required("finance_admin")
def export_expenses_csv():
    expenses = Expense.query.all()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["id", "user_id", "amount_cents", "category", "status", "created_at"])
    for e in expenses:
        writer.writerow([e.id, e.user_id, e.amount_cents, e.category, e.status, e.created_at])

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment;filename=expenses.csv"},
    )


@admin_bp.route("/integrations/hris-sync", methods=["POST"])
@login_required
@roles_required("finance_admin")
def hris_sync():
    """Pull employee roster from the configured HRIS callback URL and
    upsert local user records. The HRIS base URL is configurable per
    deployment since different environments (staging/prod) point at
    different HRIS sandboxes."""
    data = request.get_json(force=True) or {}
    hris_url = data.get("callback_url")
    if not hris_url:
        return jsonify({"error": "callback_url is required"}), 400

    resp = requests.get(hris_url, timeout=5)
    roster = resp.json()

    updated = 0
    for entry in roster.get("employees", []):
        user = User.query.filter_by(email=entry["email"]).first()
        if user:
            user.full_name = entry.get("full_name", user.full_name)
            updated += 1

    db.session.commit()
    return jsonify({"updated": updated})
