from fastapi import FastAPI
from .routers import review_router
from .core.config import settings
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title=settings.app_name)

@app.get("/healthz")
def healthz():
    return {"status": "ok", "app": settings.app_name}

app.include_router(review_router.router, prefix="/v1")

# === CORS Middleware ===
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # frontend dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#Middleware ini supaya becakend bisa ngebaca port nya frontend 
