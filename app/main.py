
from fastapi import FastAPI


app = FastAPI(
    title="OpsPilot",
    description="AI-powered operations and workflow automation platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to OpsPilot!",
        "status": "Application is running successfully"
    }
