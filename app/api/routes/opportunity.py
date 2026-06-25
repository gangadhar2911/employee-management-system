from fastapi import APIRouter
from app.schemas.opportunity import OpportunityCreate

router = APIRouter(
    prefix="/opportunities",
    tags=["Opportunities"]
)

opportunities = []


@router.post("/")
def create_opportunity(data: OpportunityCreate):

    opportunity = {
        "id": len(opportunities) + 1,
        **data.dict()
    }

    opportunities.append(opportunity)

    return opportunity


@router.get("/")
def get_opportunities():
    return opportunities


@router.put("/{opportunity_id}/stage")
def update_stage(
    opportunity_id: int,
    stage: str
):

    for opportunity in opportunities:

        if opportunity["id"] == opportunity_id:
            opportunity["stage"] = stage
            return opportunity

    return {"message": "Opportunity not found"}

@router.post("/notify")
def notify():
    return {"message": "Notification Sent"}

@router.post("/email")
def send_email():
    return {"message": "Email Sent"}