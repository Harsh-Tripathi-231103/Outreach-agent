from pydantic import BaseModel


class CampaignCreate(BaseModel):
    id: str
    name: str
    goal: str
    segment_filter: dict


class CampaignApprove(BaseModel):
    approved_by: str
