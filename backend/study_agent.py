from dotenv import load_dotenv
load_dotenv()

from pydantic_ai import Agent

study_agent = Agent(
    model="openai:gpt-4o-mini",
    system_prompt=(
        "You are an intelligent study planning agent. "
        "You create day-wise study plans based on subjects, exam dates, "
        "and daily available study hours."
    )
)
