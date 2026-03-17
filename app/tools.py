import logging
import os
import google
import vertexai
from google.adk.tools import ToolContext, VertexAiSearchTool, google_search, FunctionTool
from google.adk.tools.discovery_engine_search_tool import DiscoveryEngineSearchTool
from google.adk.tools.google_search_agent_tool import GoogleSearchAgentTool, create_google_search_agent

logger = logging.getLogger(__name__)

LLM_LOCATION = "global"
LOCATION = "us-central1"

credentials, project_id = google.auth.default()

os.environ["GOOGLE_CLOUD_PROJECT"] = project_id
os.environ["GOOGLE_CLOUD_LOCATION"] = LLM_LOCATION
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "True"

vertexai.init(project=project_id, location=LOCATION)

def create_vertex_ai_search_tool():

  data_store_region = os.getenv("DATA_STORE_REGION", "global")

  data_store_id = os.getenv(
      "DATA_STORE_ID", "fdatlas-gcp-collection_documents"
  )
  data_store_path = (
      f"projects/{project_id}/locations/{data_store_region}"
      f"/collections/default_collection/dataStores/{data_store_id}"
  )

  return VertexAiSearchTool(data_store_id=data_store_path)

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

# Module-level cache for search tools to avoid redundant initialization
_PRIMARY_SEARCH_TOOL = None
_FALLBACK_SEARCH_TOOL = None

async def search_drug_labels_with_fallback(query: str, tool_context: ToolContext) -> str:
    """
    Search for information about FDA Drug Labels, falling back to Google Search if needed.
    
    Args:
        query: The search query string.
    """
    global _PRIMARY_SEARCH_TOOL, _FALLBACK_SEARCH_TOOL
    
    # 1. Primary: Use DiscoveryEngine (client-side executable search)
    if _PRIMARY_SEARCH_TOOL is None:
        data_store_region = os.getenv("DATA_STORE_REGION", "global")
        data_store_id_val = os.getenv("DATA_STORE_ID", "fdatlas-gcp-collection_documents")
        data_store_path = f"projects/{project_id}/locations/{data_store_region}/collections/default_collection/dataStores/{data_store_id_val}"
        _PRIMARY_SEARCH_TOOL = DiscoveryEngineSearchTool(data_store_id=data_store_path)

    try:
        # Vertex AI Search (Grounding)
        # Note: DiscoveryEngineSearchTool.run_async expects args={"query": query}
        result = await _PRIMARY_SEARCH_TOOL.run_async(args={"query": query}, tool_context=tool_context)
        
        # If the result is a dict (success/results), we should format it for the agent
        if result.get("status") == "success" and (results := result.get("results", [])):
            return "\n\n".join([f"Source: {r['url']}\n{r['content']}" for r in results])
            
        logger.warning(f"\n\nVertex AI Search returned no results for query: {query}. Falling back to Google Search.\n\n")
    except Exception as e:
        logger.warning(f"\n\nVertex AI Search failed with error: {str(e)}. Falling back to Google Search.\n\n")
    
    # 2. Fallback: Use GoogleSearchAgent (client-side executable fallback)
    if _FALLBACK_SEARCH_TOOL is None:
        # Note: GoogleSearchAgentTool workaround for client-side search
        fallback_agent = create_google_search_agent(model="gemini-3-flash-preview")
        _FALLBACK_SEARCH_TOOL = GoogleSearchAgentTool(agent=fallback_agent)

    try:
        # Note: GoogleSearchAgentTool workaround for client-side search
        # According to adk/tools/google_search_agent_tool.py, it expects args={"request": ...}
        google_search_result = await _FALLBACK_SEARCH_TOOL.run_async(args={"request": query}, tool_context=tool_context)
        logger.info(f"\n\nGoogle Search result: ===== \n{google_search_result}\n\n =====")
        return google_search_result
    except Exception as fallback_err:
        logger.error(f"Both Vertex AI Search and Google Search failed: {str(fallback_err)}")
        return f"Error: All search engines are currently unavailable. Please try again later."