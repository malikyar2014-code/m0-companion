from pydantic import BaseModel, Field
from typing import Literal

class ChatRequest(BaseModel):
    user_id: str = Field(min_length=1, max_length=128)
    message: str = Field(min_length=1, max_length=8000)
    companion_name: str = Field(default="Ari", max_length=40)

class ActionProposal(BaseModel):
    id: str
    title: str
    description: str
    risk: Literal["low", "medium", "high"]
    requires_confirmation: bool = True

class ChatResponse(BaseModel):
    companion_name: str
    message: str
    action_proposal: ActionProposal | None = None

class ApprovalRequest(BaseModel):
    approved: bool
