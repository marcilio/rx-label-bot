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

import pytest
from unittest.mock import MagicMock
from app.agent import OrchestratorAgent
from google.adk.agents.callback_context import CallbackContext
from google.adk.agents import BaseAgent

class DummyAgent(BaseAgent):
    pass
from google.adk.tools.tool_context import ToolContext
from google.genai import types

def test_orchestrator_initialization():
    """Test that OrchestratorAgent initializes with correct tools and name."""
    mock_researcher = DummyAgent(name="researcher")
    mock_reviewer = DummyAgent(name="reviewer")
    
    agent = OrchestratorAgent(researcher_agent=mock_researcher, reviewer_agent=mock_reviewer)
    
    assert agent.name == "OrchestratorAgent"
    # Orchestrator has _save_answer (FunctionTool), research_tool, and reviewer_tool
    assert len(agent.tools) == 2
    assert agent.output_key == "answer"

def test_orchestrator_prepare_state_callback():
    """Test the _prepare_initial_state_callback logic."""
    mock_researcher = DummyAgent(name="researcher")
    mock_reviewer = DummyAgent(name="reviewer")
    agent = OrchestratorAgent(researcher_agent=mock_researcher, reviewer_agent=mock_reviewer)
    
    # Extract the callback from the agent instance
    callback = agent.before_agent_callback
    
    # Create a mock callback context
    mock_ctx = MagicMock(spec=CallbackContext)
    mock_ctx.state = {}
    mock_ctx.user_content = types.Content(parts=[types.Part.from_text(text="What is clinical trial X?")])
    
    callback(mock_ctx)
    
    assert mock_ctx.state["user_query"] == "What is clinical trial X?"
    assert mock_ctx.state["answer"] == "[empty]"

def test_orchestrator_save_answer_tool():
    """Test the _save_answer tool functionality."""
    mock_researcher = DummyAgent(name="researcher")
    mock_reviewer = DummyAgent(name="reviewer")
    agent = OrchestratorAgent(researcher_agent=mock_researcher, reviewer_agent=mock_reviewer)
    
    # Find the _save_answer tool (it's the first one)
    save_answer_tool = agent.tools[0]
    
    mock_tool_ctx = MagicMock(spec=ToolContext)
    mock_tool_ctx.state = {}
    
    result = save_answer_tool.func("The final answer", mock_tool_ctx)
    
    assert result == "The final answer"
    assert mock_tool_ctx.state["answer"] == "The final answer"
