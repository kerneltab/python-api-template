from pydantic import BaseModel, Field


class Course(BaseModel):
    id: str
    title: str
    credits: int = Field(ge=1, le=6)
    seats: int = Field(ge=0)
    waitlist: list[str] = Field(default_factory=list)


class WaitlistRequest(BaseModel):
    student: str = Field(min_length=1, max_length=80)


class HealthResponse(BaseModel):
    status: str
