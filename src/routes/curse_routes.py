from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Header, HTTPException, Query, status

from src.data.curse_data import courses
from src.dependencies.course_dependencies import CourseDependency
from src.schemas.course_filters import CoursesFilter
from src.schemas.course_headers import CoursesHeaders
from src.schemas.courses_schemas import Course

router = APIRouter(prefix="/courses", tags=["Courses"])


@router.get("/")
async def get_header(headers: Annotated[CoursesHeaders, Header()]):
    return headers


@router.get("", response_model=list[Course])
async def get_courses() -> list[Course]:
    print("Welcome courses")
    return courses


@router.get("/searching")
async def search_courses(filters: Annotated[CoursesFilter, Query()]) -> list[Course]:
    results: list[Course] = courses.copy()

    if filters.title is not None:
        results = [
            course
            for course in results
            if filters.title.lower() in course.title.lower()
        ]

        results = sorted(
            results,
            key=lambda course: getattr(course, filters.order_by),
            reverse=filters.sort == "desc",
        )

    return results[filters.offset : filters.offset + filters.limit]


@router.get("/{course_id}", response_model=Course)
async def get_course(course: CourseDependency) -> Course:
    return course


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


@router.put("/{course_id}", response_model=Course)
async def put_course(course_id: str, course: Course) -> Course:
    try:
        valid_id = UUID(course_id)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Invalid course ID format {error} ",
        ) from error

    for index, existing_course in enumerate(courses):
        if existing_course.id == valid_id:
            updated_course = course.model_copy(update={"id": valid_id})

            courses[index] = updated_course

            return updated_course

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, detail=f"Course not found {course_id}"
    )


@router.delete("/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_course(course: CourseDependency):
    courses.remove(course)
