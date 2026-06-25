from fastapi import APIRouter
from fastapi import BackgroundTasks

from app.services.background_tasks import (
    send_welcome_email,
    send_reset_password_email,
    generate_payroll,
    create_notification,
    generate_report
)

router = APIRouter(
    prefix="/background",
    tags=["Background Tasks"]
)


@router.post("/welcome-email")
def welcome_email(
    email: str,
    name: str,
    background_tasks: BackgroundTasks
):

    background_tasks.add_task(
        send_welcome_email,
        email,
        name
    )

    return {
        "status": True,
        "message": "Welcome email queued"
    }


@router.post("/reset-email")
def reset_email(
    email: str,
    background_tasks: BackgroundTasks
):

    background_tasks.add_task(
        send_reset_password_email,
        email
    )

    return {
        "status": True,
        "message": "Reset email queued"
    }


@router.post("/payroll")
def payroll(
    employee_id: int,
    background_tasks: BackgroundTasks
):

    background_tasks.add_task(
        generate_payroll,
        employee_id
    )

    return {
        "status": True,
        "message": "Payroll generation started"
    }


@router.post("/notification")
def notification(
    user_id: int,
    message: str,
    background_tasks: BackgroundTasks
):

    background_tasks.add_task(
        create_notification,
        user_id,
        message
    )

    return {
        "status": True,
        "message": "Notification queued"
    }


@router.post("/report")
def report(
    report_type: str,
    background_tasks: BackgroundTasks
):

    background_tasks.add_task(
        generate_report,
        report_type
    )

    return {
        "status": True,
        "message": "Report generation started"
    }