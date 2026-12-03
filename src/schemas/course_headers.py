from pydantic import BaseModel, Field


class CoursesHeaders(BaseModel):
    user_agent: str | None = None
    accept_language: str = "en-US"
    x_request_id: str = Field(min_length=5)
    x_api_version: str = "1.0"
