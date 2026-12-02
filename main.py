import uvicorn
from fastapi import FastAPI

from src.routes.root_routes import router as root_routes

app = FastAPI(title="Learning FastApi", version="1.0.0")

app.include_router(router=root_routes)

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        log_level="info",
        reload=True,
    )
