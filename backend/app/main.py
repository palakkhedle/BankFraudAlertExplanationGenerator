from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging
from app.api.routes import router
from app.config import settings

logging.basicConfig(
    level=getattr(logging, settings.LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Banking Fraud Alert Explanation Generator API",
    description="LLM-powered API for generating clear, multi-audience fraud alert explanations with intelligent guardrails",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api", tags=["Fraud Alert Explanations"])

@app.on_event("startup")
async def startup_event():
    logger.info("Starting Banking Fraud Alert Explanation Generator API")
    logger.info(f"Environment: {settings.ENVIRONMENT}")
    logger.info(f"Gemini Model: {settings.GEMINI_MODEL}")

@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Shutting down Banking Fraud Alert Explanation Generator API")

@app.get("/")
async def root():
    return {
        "message": "Banking Fraud Alert Explanation Generator API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/api/health"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
