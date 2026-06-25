from app.core.database import engine, Base

from app.models.role import Role
from app.models.user import User
from app.models.department import Department
from app.models.designation import Designation
from app.models.employee import Employee
from app.models.attendance import Attendance
from app.models.leave import Leave
from app.models.salary_structure import SalaryStructure
from app.models.category import Category
from app.models.supplier import Supplier
from app.models.product import Product
from app.models.project import Project
from app.models.project_task import ProjectTask
from app.models.client import Client
from app.models.lead import Lead
from app.models.ticket import Ticket
from app.models.audit_log import AuditLog
def init():
    Base.metadata.create_all(bind=engine)
    print("All Tables Created Successfully")
    Leave.metadata.create_all(bind=engine)
    SalaryStructure.metadata.create_all(bind=engine)
    Category.metadata.create_all(bind=engine)
    Supplier.metadata.create_all(bind=engine)
    Product.metadata.create_all(bind=engine)
    Project.metadata.create_all(bind=engine)
    ProjectTask.metadata.create_all(bind=engine)
    Client.metadata.create_all(bind=engine)
    Lead.metadata.create_all(bind=engine)
    Ticket.metadata.create_all(bind=engine)  
    Base.metadata.create_all(bind=engine)
    

if __name__ == "__main__":
    init()