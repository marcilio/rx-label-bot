from google.adk.agents import LlmAgent
from app.app_utils.models import get_model, ModelType, ModelFamily
from app.subagents.reviewer.prompt import PROMPT

def create_agent():
  return LlmAgent(
    name="ReviewerAgent",
    instruction=PROMPT,
    model=get_model(ModelFamily.ANTHROPIC, ModelType.PRO),
  )

reviewer_agent = create_agent()