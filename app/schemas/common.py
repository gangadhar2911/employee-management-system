from pydantic import BaseModel


class SuccessResponse(BaseModel):
    status: bool
    message: str