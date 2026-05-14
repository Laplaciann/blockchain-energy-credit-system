from fastapi import FastAPI

app = FastAPI(
    title="Blockchain Energy Credit System",
    version="1.0.0"
)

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