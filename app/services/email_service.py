from fastapi import BackgroundTasks


def send_email(
    email: str,
    subject: str,
    message: str
):
    print("=" * 50)
    print("EMAIL SENT")
    print(f"To: {email}")
    print(f"Subject: {subject}")
    print(f"Message: {message}")
    print("=" * 50)

    return {
        "status": True,
        "message": "Email sent successfully"
    }


def send_background_email(
    background_tasks: BackgroundTasks,
    email: str,
    subject: str,
    message: str
):
    background_tasks.add_task(
        send_email,
        email,
        subject,
        message
    )

    return {
        "status": True,
        "message": "Email queued successfully"
    }