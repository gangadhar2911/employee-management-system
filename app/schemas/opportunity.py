from pydantic import BaseModel


class OpportunityCreate(BaseModel):
    client_id: int
    title: str
    value: float
    stage: str


class OpportunityResponse(OpportunityCreate):
    id: int

    class Config:
        from_attributes = True