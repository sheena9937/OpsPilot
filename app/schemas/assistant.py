
from pydantic import BaseModel, Field


class AssistantRequest(BaseModel):
    prompt: str = Field(
        ...,
        min_length=3,
        max_length=2000,
        description="The user's question or instruction for the AI assistant"
    )
