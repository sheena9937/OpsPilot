
from fastapi import APIRouter, HTTPException

from app.schemas.assistant import AssistantRequest
from app.services.gemini_service import generate_response


router = APIRouter()


@router.post("/assistant/ask")
def ask_assistant(request: AssistantRequest):

    try:
        answer = generate_response(request.prompt)

        return {
            "message": "Response generated successfully!",
            "prompt": request.prompt,
            "answer": answer
        }

    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail="Unable to generate a response from Gemini."
        ) from error
