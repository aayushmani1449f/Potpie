import asyncio
import json
from study_agent import study_agent
from agent_models import StudyPlanResponse

def clean_json(text: str) -> str:
    return text.strip().removeprefix("```json").removesuffix("```").strip()

async def main():
    prompt = (
        "Subjects: Math, Physics\n"
        "Exam in 7 days\n"
        "Daily available hours: 4\n"
        "Return JSON strictly matching the schema"
    )

    result = await study_agent.run(prompt)

    raw_output = result.output
    cleaned = clean_json(raw_output)
    parsed = json.loads(cleaned)

    validated = StudyPlanResponse.model_validate(parsed)
    print(validated)


asyncio.run(main())
