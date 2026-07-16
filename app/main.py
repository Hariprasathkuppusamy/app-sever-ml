import os
from fastapi import FastAPI
from app.routers import predict, health

app = FastAPI(title="ML Service")

app.include_router(health.router)
app.include_router(predict.router)

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("app.main:app", host="0.0.0.0", port=port, reload=True)
