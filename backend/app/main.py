from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import ChatRequest, ChatResponse, ApprovalRequest
from app.companion import reply_to

app = FastAPI(title="M0 Companion API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict to the Android app / deployed origins before production.
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok", "service": "m0-companion-api"}

@app.post("/v1/chat", response_model=ChatResponse)
def chat(payload: ChatRequest):
    return reply_to(payload)

@app.post("/v1/actions/{action_id}/approval")
def record_approval(action_id: str, payload: ApprovalRequest):
    # Records the user's decision only. This endpoint never executes device actions.
    return {"action_id": action_id, "approved": payload.approved,
            "message": "Decision recorded; Android client remains responsible for execution."}
