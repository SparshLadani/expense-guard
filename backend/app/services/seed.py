from werkzeug.security import generate_password_hash
from app import db
from app.models import User


def seed_data():
    if User.query.count() > 0:
        return

    finance_admin = User(
        email="finance.admin@expenseguard.io",
        password_hash=generate_password_hash("ChangeMe123!"),
        full_name="Priya Nair",
        role="finance_admin",
    )
    db.session.add(finance_admin)
    db.session.commit()

    manager = User(
        email="manager@expenseguard.io",
        password_hash=generate_password_hash("ChangeMe123!"),
        full_name="Daniel Osei",
        role="manager",
    )
    db.session.add(manager)
    db.session.commit()

    employee = User(
        email="employee@expenseguard.io",
        password_hash=generate_password_hash("ChangeMe123!"),
        full_name="Sam Rivera",
        role="employee",
        manager_id=manager.id,
    )
    db.session.add(employee)
    db.session.commit()
