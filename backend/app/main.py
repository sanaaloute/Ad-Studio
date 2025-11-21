from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, templates, ai, banner
from app.database import engine, Base

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Ad Studio API",
    description="AI Ad Banner Generator Platform",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(templates.router, prefix="/templates", tags=["templates"])
app.include_router(ai.router, prefix="/ai", tags=["ai"])
app.include_router(banner.router, prefix="/banner", tags=["banner"])


@app.get("/")
async def root():
    return {"message": "Ad Studio API", "version": "1.0.0"}


@app.get("/health")
async def health():
    return {"status": "healthy"}

