import os
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from loguru import logger
from dotenv import load_dotenv

from app.utils.logging_utils import setup_logging
from app.routers import health, scene, detection, ocr, voice, navigation, face, translation, currency, priority, navigation_decision, assistant
from app.ai.model_registry import ModelRegistry
from app.models.common_models import APIError

load_dotenv()

setup_logging(os.getenv("LOG_LEVEL", "INFO"))

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Application startup: Loading AI models")
    registry = ModelRegistry()
    registry.load_all_models()
    yield
    logger.info("Application shutdown: Unloading AI models")
    # Add unload logic if necessary

app = FastAPI(
    title=os.getenv("APP_NAME", "WSAL AI Assistant"),
    description="AI Backend for visually impaired assistant",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs"
)
@app.get("/")
def home():
    return {"status": "success", "message": "Smart Companion API is running"}
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content=APIError(detail="Internal server error").model_dump()
    )

app.include_router(health.router, prefix="/api/v1")
app.include_router(scene.router, prefix="/api/v1/ai")
app.include_router(detection.router, prefix="/api/v1/ai")
app.include_router(ocr.router, prefix="/api/v1/ai")
app.include_router(voice.router, prefix="/api/v1/ai")
app.include_router(navigation.router, prefix="/api/v1/ai")
app.include_router(face.router, prefix="/api/v1/ai")
app.include_router(translation.router, prefix="/api/v1/ai")
app.include_router(currency.router, prefix="/api/v1/ai")
app.include_router(priority.router, prefix="/api/v1/ai")
app.include_router(navigation_decision.router, prefix="/api/v1/ai")
app.include_router(assistant.router, prefix="/api/v1/ai")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
