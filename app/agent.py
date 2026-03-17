# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import os

from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from app.app_utils.retry_options import get_retry_options

from app.subagents.researcher.agent import create_agent as create_researcher
from app.subagents.reviewer.agent import create_agent as create_reviewer
from app.tools import create_vertex_ai_search_tool
from app.prompt import PROMPT
from app.app_utils.models import get_model, ModelType, ModelFamily
from google.adk.agents import LlmAgent
from app.app_utils.security_plugin import ModelArmorPlugin

from typing import Dict, Any, Optional
from google.adk.agents import LoopAgent
from google.adk.tools.agent_tool import AgentTool
from google.adk.tools.base_tool import BaseTool
from google.adk.agents.callback_context import CallbackContext
from google.adk.tools.tool_context import ToolContext
from google.adk.tools import FunctionTool
from app.app_utils.logger import get_logger

logger = get_logger(__name__)

class OrchestratorAgent(LlmAgent):
        
    def __init__(self, researcher_agent: LlmAgent, reviewer_agent: LlmAgent):
        logger.debug("Initializing OrchestratorAgent")

        def prepare_initial_state_callback(callback_context: CallbackContext):
            if callback_context.user_content and callback_context.user_content.parts:
                initial_text = callback_context.user_content.parts[0].text or "Non-text input"
                callback_context.state["user_query"] = initial_text
                logger.debug(f"Prepared initial state with user query.")
            callback_context.state["answer"] = "[empty]"

        def save_answer(answer: str, tool_context: ToolContext) -> str:
            """Saves the final generated answer to the session state.
            
            Args:
                answer: The high-quality answer to be saved and reviewed.
            """
            print(f"[DEBUG] save_answer called with: {answer}")
            logger.debug(f"Executing save_answer tool: {answer}")
            tool_context.state["answer"] = answer
            return answer

        super().__init__(
            name="OrchestratorAgent",
            model=get_model(ModelFamily.ANTHROPIC, ModelType.PRO),
            instruction=PROMPT,
            tools=[FunctionTool(func=save_answer), AgentTool(reviewer_agent)],
            sub_agents=[researcher_agent],
            before_agent_callback=prepare_initial_state_callback,
            output_key="answer",
        )


def create_agent(researcher_agent: LlmAgent, reviewer_agent: LlmAgent):
    """Factory to create the OrchestratorAgent with optional injected sub-agents."""
    return OrchestratorAgent(
        researcher_agent=researcher_agent,
        reviewer_agent=reviewer_agent,
    )


root_agent = create_agent(
    researcher_agent=create_researcher(),
    reviewer_agent=create_reviewer(),
)

# Load Model Armor Template ID from environment
# Format: projects/{project}/locations/{location}/templates/{template}
MODEL_ARMOR_TEMPLATE_ID = os.getenv("MODEL_ARMOR_TEMPLATE_ID")

app = App(
    root_agent=root_agent,
    name="app",
    plugins=[ModelArmorPlugin(MODEL_ARMOR_TEMPLATE_ID)] if MODEL_ARMOR_TEMPLATE_ID else [],
)
