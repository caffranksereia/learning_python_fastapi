import uvicorn
from fastapi import FastAPI

from src.routes.auth_routes import router as auth_routes
from src.routes.curse_routes import router as course_router
from src.routes.root_routes import router as root_routes
from src.schemas.server_config import ServerConfig

app = FastAPI(
    title="API Courses JeKa", version="0.0.1", description="API for courses JeKa"
)

app.include_router(router=root_routes)
app.include_router(router=course_router)
app.include_router(router=auth_routes)


def get_config() -> ServerConfig:  # -> dict[str, Any]:# -> dict[str, Any]:
    return {
        "app": "main:app",
        "host": "127.0.0.1",
        "port": 8000,
        "log_level": "debug",
        "reload": True,
    }


if __name__ == "__main__":
    config = get_config()
    uvicorn.run(**config)
