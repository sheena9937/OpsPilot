
from fastapi import FastAPI
from app.api.routes.health import router as health_router
from app.api.routes.assistant import router as assistant_router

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


app.include_router(
    health_router,
    prefix="/api/v1",
    tags=["Health"]
)

app.include_router(
    assistant_router,
    prefix="/api/v1",
    tags=["Assistant"]
)
