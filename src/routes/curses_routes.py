from uuid import UUID

from fastapi import APIRouter, HTTPException, status

from src.data.curses_data import courses
from src.models.models import Course

router = APIRouter(prefix="/courses", tags=["Courses"])


@router.get("", response_model=list[Course])
async def get_courses() -> list[Course]:
    print("Welcome courses")
    return courses


@router.get('/{course_id}',response_model=Course)
async def get_course_by_id(course_id:UUID) -> Course:

    for course in courses:
         if course.id == course_id:
            return course

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Course not found",
    )
