from fastapi import FastAPI
from dotenv import load_dotenv
import asyncio
import json

from agent_models import StudyPlanRequest, StudyPlanResponse
from study_agent import study_agent

load_dotenv()

app = FastAPI()

def clean_json(text: str) -> str:
    return text.strip().removeprefix("```json").removesuffix("```").strip()

@app.post("/generate-plan", response_model=StudyPlanResponse)
async def generate_study_plan(request: StudyPlanRequest):
    prompt = (
        f"Subjects: {', '.join(request.subjects)}\n"
        f"Exam in {request.exam_days} days\n"
        f"Daily available hours: {request.daily_hours}\n"
        f"Return JSON strictly matching the schema"
    )

    result = await study_agent.run(prompt)
    parsed = json.loads(clean_json(result.output))

    return StudyPlanResponse.model_validate(parsed)
