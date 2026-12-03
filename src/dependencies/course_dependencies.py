from typing import Annotated
from uuid import UUID

from fastapi import Depends, HTTPException, status

from src.data.curse_data import courses
from src.schemas.courses_schemas import Course


def get_course_by_id(course_id: UUID) -> Course:
    for course in courses:
        if course.id == course_id:
            return course

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Course not found {course_id}",
    )


CourseDependency = Annotated[Course, Depends(get_course_by_id)]
