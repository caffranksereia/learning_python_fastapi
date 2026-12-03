from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class CoursesFilter(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str | None = Field(default=None, min_length=2, max_length=100)

    limit: int = Field(default=10, ge=1, le=100)
    offset: int = Field(default=0, ge=0)

    order_by: Literal["title", "id"] = "title"
    sort: Literal["asc", "desc"] = "asc"
