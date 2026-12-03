from datetime import timedelta
from uuid import UUID, uuid4

from pydantic import BaseModel, Field, field_serializer


class Course(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    title: str
    lesson_count: int
    duration: timedelta

    @field_serializer("duration", when_used="json")
    def serialize_duration(self, duration: timedelta) -> float:
        return duration.total_seconds() / 3600
