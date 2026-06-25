from datetime import datetime


# ==========================================
# SEND EMAIL TASK
# ==========================================
def send_welcome_email(
    email: str,
    name: str
):
    print(
        f"[{datetime.now()}] Welcome email sent to {name} ({email})"
    )


# ==========================================
# PASSWORD RESET EMAIL
# ==========================================
def send_reset_password_email(
    email: str
):
    print(
        f"[{datetime.now()}] Password reset email sent to {email}"
    )


# ==========================================
# PAYROLL GENERATION TASK
# ==========================================
def generate_payroll(
    employee_id: int
):
    print(
        f"[{datetime.now()}] Payroll generated for Employee ID {employee_id}"
    )


# ==========================================
# NOTIFICATION TASK
# ==========================================
def create_notification(
    user_id: int,
    message: str
):
    print(
        f"[{datetime.now()}] Notification sent to User {user_id}"
    )
    print(message)


# ==========================================
# REPORT GENERATION TASK
# ==========================================
def generate_report(
    report_type: str
):
    print(
        f"[{datetime.now()}] {report_type} report generated"
    )


# ==========================================
# INVENTORY ALERT TASK
# ==========================================
def low_stock_alert(
    product_name: str,
    quantity: int
):
    print(
        f"[{datetime.now()}] Low stock alert"
    )

    print(
        f"Product: {product_name}"
    )

    print(
        f"Remaining Quantity: {quantity}"
    )