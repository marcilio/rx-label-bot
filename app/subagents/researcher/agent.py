from google.adk.agents import LlmAgent
from google.adk.tools import VertexAiSearchTool, FunctionTool

from app.subagents.researcher.prompt import PROMPT
from app.tools import create_vertex_ai_search_tool, search_drug_labels_with_fallback
from app.app_utils.models import get_model, ModelType, ModelFamily


from typing import Union

def create_agent(search_tool: Union[VertexAiSearchTool, FunctionTool] = None):
  if search_tool is None:
    # Use the new graceful search wrapper by default
    search_tool = FunctionTool(search_drug_labels_with_fallback)
  return LlmAgent(
    name="ResearcherAgent",
    instruction=PROMPT,
    model=get_model(ModelFamily.GEMINI, ModelType.LITE),
    tools=[search_tool],
  )

researcher_agent = create_agent()

