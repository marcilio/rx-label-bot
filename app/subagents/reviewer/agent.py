from google.adk.agents import LlmAgent
from app.app_utils.models import get_model, ModelType, ModelFamily
from app.subagents.reviewer.prompt import PROMPT
from app.tools import set_state_variable


def create_agent():
  return LlmAgent(
    name="ReviewerAgent",
    instruction=PROMPT,
    model=get_model(ModelFamily.ANTHROPIC, ModelType.PRO),
    # tools=[set_state_variable],
  )

reviewer_agent = create_agent()