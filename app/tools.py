import os
import google
import vertexai
from google.adk.tools import VertexAiSearchTool

LLM_LOCATION = "global"
LOCATION = "us-central1"

credentials, project_id = google.auth.default()
vertexai.init(project=project_id, location=LOCATION)

def create_vertex_ai_search_tool():

  os.environ["GOOGLE_CLOUD_PROJECT"] = project_id
  os.environ["GOOGLE_CLOUD_LOCATION"] = LLM_LOCATION
  os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "True"
  data_store_region = os.getenv("DATA_STORE_REGION", "global")

  data_store_id = os.getenv(
      "DATA_STORE_ID", "fdatlas-gcp-collection_documents"
  )
  data_store_path = (
      f"projects/{project_id}/locations/{data_store_region}"
      f"/collections/default_collection/dataStores/{data_store_id}"
  )

  return VertexAiSearchTool(data_store_id=data_store_path)

from google.adk.tools import ToolContext

def set_state_variable(tool_context: ToolContext, var_name: str, var_value: str) -> str:
    """
    Sets a specific variable in the agent's internal state.
    
    Args:
        var_name: The name of the state variable to update.
        var_value: The value to assign to that variable.
    """
    # Access the session state and update it
    tool_context.state[var_name] = var_value
    
    return f"\n\nSuccessfully set {var_name} to '{var_value}' in the session state.\n"