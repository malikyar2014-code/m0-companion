from uuid import uuid4
from app.schemas import ChatRequest, ChatResponse, ActionProposal

SYSTEM_STYLE = (
    "You are a warm, honest, respectful AI companion. You are software, not a human. "
    "Never claim to have performed an action unless a trusted tool confirms it. "
    "For phone tasks, propose an action and wait for explicit user approval."
)

def reply_to(payload: ChatRequest) -> ChatResponse:
    text = payload.message.strip()
    lowered = text.lower()

    # Safe deterministic starter. Replace with a real model provider adapter later.
    if any(term in lowered for term in ("open whatsapp", "open youtube", "set an alarm")):
        action = ActionProposal(
            id=str(uuid4()),
            title="Phone action requested",
            description=f"Proposed task based on: {text}",
            risk="medium",
            requires_confirmation=True,
        )
        return ChatResponse(
            companion_name=payload.companion_name,
            message="I can help with that. Here's the action I'm proposing. Please review and approve it on your phone before I proceed.",
            action_proposal=action,
        )

    return ChatResponse(
        companion_name=payload.companion_name,
        message=f"I'm here with you. You said: {text}\n\nI'm running in starter mode right now; we'll connect the full AI brain next.",
    )
