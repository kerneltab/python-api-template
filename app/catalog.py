from copy import deepcopy

from app.models import Course

_COURSES: dict[str, Course] = {
    "cs101": Course(id="cs101", title="Intro to Computing", credits=4, seats=2, waitlist=[]),
    "math220": Course(id="math220", title="Linear Algebra", credits=3, seats=0, waitlist=["jordan"]),
    "phys150": Course(id="phys150", title="Mechanics", credits=4, seats=12, waitlist=[]),
}


def list_courses() -> list[Course]:
    return [deepcopy(course) for course in _COURSES.values()]


def get_course(course_id: str) -> Course | None:
    course = _COURSES.get(course_id)
    return deepcopy(course) if course else None


def join_waitlist(course_id: str, student: str) -> Course | None:
    course = _COURSES.get(course_id)
    if course is None:
        return None
    if student not in course.waitlist:
        course.waitlist.append(student)
    return deepcopy(course)
