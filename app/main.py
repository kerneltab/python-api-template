from fastapi import FastAPI, HTTPException

from app.catalog import get_course, join_waitlist, list_courses
from app.models import Course, HealthResponse, WaitlistRequest

app = FastAPI(title="Course Catalog", version="0.1.0")


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok")


@app.get("/courses", response_model=list[Course])
def courses() -> list[Course]:
    return list_courses()


@app.get("/courses/{course_id}", response_model=Course)
def course(course_id: str) -> Course:
    found = get_course(course_id)
    if found is None:
        raise HTTPException(status_code=404, detail="Course not found")
    return found


@app.post("/courses/{course_id}/waitlist", response_model=Course)
def waitlist(course_id: str, body: WaitlistRequest) -> Course:
    updated = join_waitlist(course_id, body.student)
    if updated is None:
        raise HTTPException(status_code=404, detail="Course not found")
    return updated
