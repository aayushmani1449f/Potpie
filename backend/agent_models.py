from pydantic import BaseModel, Field
from typing import List

class DayPlan(BaseModel):
    day: int
    subject: str
    topics: List[str]
    hours: int | None = None
    hours_allocated: int | None = None

class StudyPlanResponse(BaseModel):
    study_plan: List[DayPlan] = Field(alias="study_plan")

    class Config:
        populate_by_name = True


class StudyPlanRequest(BaseModel):
    subjects: list[str]
    exam_days: int
    daily_hours: int


