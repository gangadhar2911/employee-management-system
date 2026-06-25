from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.payroll import Payroll
from app.schemas.payroll import (
    PayrollCreate,
    PayrollResponse
)

from app.schemas.payslip import PayslipResponse

router = APIRouter(
    prefix="/payroll",
    tags=["Payroll Management"]
)


# =====================================
# GENERATE PAYROLL
# =====================================
@router.post("/generate")
def generate_payroll(
    payload: PayrollCreate,
    db: Session = Depends(get_db)
):

    net_salary = (
        payload.basic_salary
        + payload.hra
        + payload.allowance
        + payload.bonus
        - payload.pf
        - payload.tax
    )

    payroll = Payroll(
        employee_id=payload.employee_id,
        basic_salary=payload.basic_salary,
        hra=payload.hra,
        allowance=payload.allowance,
        bonus=payload.bonus,
        pf=payload.pf,
        tax=payload.tax,
        net_salary=net_salary
    )

    db.add(payroll)
    db.commit()
    db.refresh(payroll)

    return {
        "status": True,
        "message": "Payroll generated successfully",
        "payroll_id": payroll.id,
        "net_salary": net_salary
    }


# =====================================
# GET ALL PAYROLLS
# =====================================
@router.get("/")
def get_all_payrolls(
    db: Session = Depends(get_db)
):

    payrolls = db.query(Payroll).all()

    return {
        "status": True,
        "count": len(payrolls),
        "data": payrolls
    }


# =====================================
# GET PAYROLL BY ID
# =====================================
@router.get("/{payroll_id}")
def get_payroll(
    payroll_id: int,
    db: Session = Depends(get_db)
):

    payroll = (
        db.query(Payroll)
        .filter(Payroll.id == payroll_id)
        .first()
    )

    if not payroll:
        raise HTTPException(
            status_code=404,
            detail="Payroll not found"
        )

    return payroll


# =====================================
# GET LATEST PAYSLIP
# =====================================
@router.get(
    "/payslip/{employee_id}",
    response_model=PayslipResponse
)
def get_payslip(
    employee_id: int,
    db: Session = Depends(get_db)
):

    payroll = (
        db.query(Payroll)
        .filter(
            Payroll.employee_id == employee_id
        )
        .order_by(Payroll.id.desc())
        .first()
    )

    if not payroll:
        raise HTTPException(
            status_code=404,
            detail="Payslip not found"
        )

    return payroll


# =====================================
# PAYSLIP HISTORY
# =====================================
@router.get("/payslip-history/{employee_id}")
def payslip_history(
    employee_id: int,
    db: Session = Depends(get_db)
):

    payrolls = (
        db.query(Payroll)
        .filter(
            Payroll.employee_id == employee_id
        )
        .all()
    )

    return {
        "status": True,
        "total_records": len(payrolls),
        "data": payrolls
    }


# =====================================
# DELETE PAYROLL
# =====================================
@router.delete("/{payroll_id}")
def delete_payroll(
    payroll_id: int,
    db: Session = Depends(get_db)
):

    payroll = (
        db.query(Payroll)
        .filter(Payroll.id == payroll_id)
        .first()
    )

    if not payroll:
        raise HTTPException(
            status_code=404,
            detail="Payroll not found"
        )

    db.delete(payroll)
    db.commit()

    return {
        "status": True,
        "message": "Payroll deleted successfully"
    }