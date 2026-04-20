from pydantic import BaseModel

class MessageRequest(BaseModel):
    message: str

class MessageResponse(BaseModel):
    emotion: str
    risk: str
    risk_score: int
    reply: str

class WeeklySummaryRequest(BaseModel):
    entries: list[str]

class WeeklySummaryResponse(BaseModel):
    summary: str