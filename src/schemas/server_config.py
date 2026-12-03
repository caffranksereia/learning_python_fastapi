from typing import TypedDict


class ServerConfig(TypedDict):
    app: str
    host: str
    port: int
    log_level: str
    reload: bool
