from pydantic import BaseModel

class ReviewResponse(BaseModel):
    suitable: bool
    reason: str
    strengths: list[str]
