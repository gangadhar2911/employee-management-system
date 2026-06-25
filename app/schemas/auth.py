from pydantic import BaseModel, ConfigDict
from datetime import datetime


class AuditLogResponse(BaseModel):
    id: int
    user_id: int
    action: str
    module: str
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )