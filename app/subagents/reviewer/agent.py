from google.adk.agents import LlmAgent
from app.app_utils.models import get_model, ModelType
from app.subagents.reviewer.prompt import PROMPT
from app.app_utils.tools import set_state_variable

reviewer_agent = LlmAgent(
    name="ReviewerAgent",
    instruction=PROMPT,
    model=get_model(ModelType.PRO),
    tools=[set_state_variable],
)