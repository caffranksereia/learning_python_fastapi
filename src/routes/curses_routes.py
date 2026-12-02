from uuid import UUID

from fastapi import APIRouter, HTTPException, status

from src.data.curses_data import courses
from src.models.models import Course

router = APIRouter(prefix="/courses", tags=["Courses"])


@router.get("", response_model=list[Course])
async def get_courses() -> list[Course]:
    print("Welcome courses")
    return courses


@router.get("/{course_id}", response_model=Course)
async def get_course_by_id(course_id: str) -> Course:
    try:
        valid_id = UUID(course_id)

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Invalid course ID format",
        ) from error

    for course in courses:
        if course.id == valid_id:
            return course

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Course not found",
    )


@router.post("", response_model=Course, status_code=status.HTTP_201_CREATED)
async def post_course(course: Course):
    for existing_course in courses:
        if existing_course.id == course.id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Course ID {course.id} already exists",
            )
    courses.append(course)

    return course
