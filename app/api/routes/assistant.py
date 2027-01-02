
from fastapi import APIRouter

from app.schemas.assistant import AssistantRequest


router = APIRouter()


@router.post("/assistant/ask")
def ask_assistant(request: AssistantRequest):
    return {
        "message": "Your prompt was received successfully!",
        "received_prompt": request.prompt
    }
