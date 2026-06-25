from fastapi import FastAPI, Request

# ==========================================
# RATE LIMITING
# ==========================================
from slowapi.middleware import SlowAPIMiddleware
from slowapi.errors import RateLimitExceeded
from slowapi.extension import _rate_limit_exceeded_handler

from app.core.rate_limiter import limiter


# ==========================================
# ROUTERS
# ==========================================

from app.api.routes.auth import router as auth_router
from app.api.routes.refresh_token import router as refresh_router
from app.api.routes.token import router as token_router
from app.api.routes.password import router as password_router

from app.api.routes.department import router as department_router
from app.api.routes.designation import router as designation_router
from app.api.routes.employee import router as employee_router

from app.api.routes.attendance import router as attendance_router
from app.api.routes.leave import router as leave_router

from app.api.routes.payroll import router as payroll_router

from app.api.routes.category import router as category_router
from app.api.routes.supplier import router as supplier_router
from app.api.routes.product import router as product_router
from app.api.routes.inventory import router as inventory_router
from app.api.routes.stock import router as stock_router

from app.api.routes.project import router as project_router
from app.api.routes.project_task import router as project_task_router
from app.api.routes.timesheet import router as timesheet_router

from app.api.routes.client import router as client_router
from app.api.routes.lead import router as lead_router
from app.api.routes.opportunity import router as opportunity_router

from app.api.routes.ticket import router as ticket_router
from app.api.routes.ticket_assignment import router as ticket_assignment_router

from app.api.routes.notification import router as notification_router

from app.api.routes.audit_log import router as audit_router

from app.api.routes.reports import router as reports_router
from app.api.routes.dashboard import router as dashboard_router

from app.api.routes.role import router as role_router
from app.api.routes.user import router as user_router

from app.api.routes.permission import router as permission_router
from app.api.routes.role_permission import router as role_permission_router

from app.api.routes.salary_structure import router as salary_structure_router

from app.api.routes.email import router as email_router
from app.api.routes.background import router as background_router
from app.api.routes.redis_test import router as redis_router


# ==========================================
# APP
# ==========================================

app = FastAPI(
    title="Employee Management System",
    version="1.0.0",
    description="Employee Management System API"
)


# ==========================================
# RATE LIMITER CONFIG
# ==========================================

app.state.limiter = limiter

app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler
)

app.add_middleware(
    SlowAPIMiddleware
)


# ==========================================
# AUTH
# ==========================================

app.include_router(auth_router)
app.include_router(refresh_router)
app.include_router(token_router)
app.include_router(password_router)


# ==========================================
# EMPLOYEE
# ==========================================

app.include_router(role_router)
app.include_router(user_router)

app.include_router(department_router)
app.include_router(designation_router)
app.include_router(employee_router)


# ==========================================
# ATTENDANCE
# ==========================================

app.include_router(attendance_router)
app.include_router(leave_router)


# ==========================================
# PAYROLL
# ==========================================

app.include_router(payroll_router)
app.include_router(salary_structure_router)


# ==========================================
# INVENTORY
# ==========================================

app.include_router(category_router)
app.include_router(supplier_router)
app.include_router(product_router)
app.include_router(inventory_router)
app.include_router(stock_router)


# ==========================================
# PROJECTS
# ==========================================

app.include_router(project_router)
app.include_router(project_task_router)
app.include_router(timesheet_router)


# ==========================================
# CRM
# ==========================================

app.include_router(client_router)
app.include_router(lead_router)
app.include_router(opportunity_router)


# ==========================================
# SUPPORT
# ==========================================

app.include_router(ticket_router)
app.include_router(ticket_assignment_router)


# ==========================================
# NOTIFICATION
# ==========================================

app.include_router(notification_router)


# ==========================================
# AUDIT
# ==========================================

app.include_router(audit_router)


# ==========================================
# PERMISSIONS
# ==========================================

app.include_router(permission_router)
app.include_router(role_permission_router)


# ==========================================
# REPORTS
# ==========================================

app.include_router(reports_router)
app.include_router(dashboard_router)


# ==========================================
# EMAIL
# ==========================================

app.include_router(email_router)

app.include_router(redis_router)

# ==========================================
# BACKGROUND TASKS
# ==========================================

app.include_router(background_router)


# ==========================================
# ROOT
# ==========================================

@app.get("/")
@limiter.limit("20/minute")
async def root(request: Request):
    return {
        "status": True,
        "message": "Employee Management System API Running Successfully"
    }


# ==========================================
# HEALTH
# ==========================================

@app.get("/health")
@limiter.limit("10/minute")
async def health_check(request: Request):
    return {
        "status": True,
        "message": "Server Healthy"
    }