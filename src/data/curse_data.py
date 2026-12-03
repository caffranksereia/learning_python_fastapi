from datetime import timedelta

from src.schemas.courses_schemas import Course

courses: list[Course] = [
    Course(
        title="Programming for Beginner", lesson_count=112, duration=timedelta(hours=40)
    ),
    Course(
        title="Algorithms and Programming Logic",
        lesson_count=80,
        duration=timedelta(hours=40),
    ),
]
