import uvicorn
from fastapi import FastAPI

from src.models.server_config_models import ServerConfig
from src.routes.curses_routes import router as course_router
from src.routes.root_routes import router as root_routes

app = FastAPI(title="Learning FastApi", version="1.0.0")

app.include_router(router=root_routes)
app.include_router(router=course_router)

def get_config()-> ServerConfig:# -> dict[str, Any]:# -> dict[str, Any]:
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
