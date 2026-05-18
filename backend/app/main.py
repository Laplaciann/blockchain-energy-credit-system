from fastapi import FastAPI

from app.db.database import engine
from app.db.models import Base

from app.api.users import router as user_router
from app.api.producers import router as producer_router
from app.api.generation import router as generation_router
from app.api.tokens import router as token_router
from app.api.transactions import router as transaction_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Blockchain Energy Credit System",
    version="1.0.0"
)

app.include_router(user_router)
app.include_router(producer_router)
app.include_router(generation_router)
app.include_router(token_router)
app.include_router(transaction_router)

@app.get("/")
def root():
    return {
        "message": "Blockchain Energy Credit System API running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }