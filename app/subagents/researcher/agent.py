import os
import google
import vertexai
from google.adk.agents import LlmAgent

from app.subagents.researcher.prompt import PROMPT
from app.retrievers import create_search_tool
from app.app_utils.models import get_model, ModelType

LLM_LOCATION = "global"
LOCATION = "us-central1"

credentials, project_id = google.auth.default()
os.environ["GOOGLE_CLOUD_PROJECT"] = project_id
os.environ["GOOGLE_CLOUD_LOCATION"] = LLM_LOCATION
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "True"

vertexai.init(project=project_id, location=LOCATION)

data_store_region = os.getenv("DATA_STORE_REGION", "global")
data_store_id = os.getenv(
    "DATA_STORE_ID", "fdatlas-gcp-collection_documents"
)
data_store_path = (
    f"projects/{project_id}/locations/{data_store_region}"
    f"/collections/default_collection/dataStores/{data_store_id}"
)

vertex_search_tool = create_search_tool(data_store_path)

researcher_agent = LlmAgent(
  name="ResearcherAgent",
  instruction=PROMPT,
  model=get_model(ModelType.LITE),
  tools=[vertex_search_tool],
)
