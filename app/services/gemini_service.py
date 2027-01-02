
from google import genai

from app.core.config import GEMINI_API_KEY


# Create a Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)

# Choose the Gemini model
MODEL_NAME = "gemini-3.8-flash"


def generate_response(prompt: str) -> str:
    """Send a prompt to Gemini and return its response."""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text
