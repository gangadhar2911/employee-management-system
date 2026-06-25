from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.models.permission import Permission


permissions = [
    ("employee_create", "Create Employee"),
    ("employee_update", "Update Employee"),
    ("employee_delete", "Delete Employee"),
    ("employee_view", "View Employee"),
    ("payroll_create", "Create Payroll"),
    ("payroll_view", "View Payroll"),
    ("inventory_create", "Create Inventory"),
    ("inventory_update", "Update Inventory"),
]


def seed_permissions():
    db: Session = SessionLocal()

    try:
        for name, description in permissions:

            existing = (
                db.query(Permission)
                .filter(Permission.name == name)
                .first()
            )

            if not existing:
                permission = Permission(
                    name=name,
                    description=description
                )

                db.add(permission)

        db.commit()

        print("Permissions inserted successfully")

    except Exception as e:
        db.rollback()
        print(f"Error: {e}")

    finally:
        db.close()


if __name__ == "__main__":
    seed_permissions()