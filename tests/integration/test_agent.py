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

from google.adk.agents.run_config import RunConfig, StreamingMode
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.tools import FunctionTool, ToolContext
from google.genai import types

from app.agent import create_agent as create_root_agent
from app.subagents.researcher.agent import create_agent as create_researcher
from app.subagents.reviewer.agent import create_agent as create_reviewer

test_app_name = "test_app"
test_user_id = "test_user"
test_query = "What is the active ingredient in Tylenol?"
test_search_response = "The active ingredient in Tylenol is acetaminophen."

def create_mock_search_tool(answer: str):
    """Returns a mock FunctionTool that injects our test signal."""
    def vertex_ai_search(query: str, tool_context: ToolContext) -> str:
        """Searches the FDA Drug Label database for relevant information.
        Args:
            query: The search query string.
        """
        print(f"\n\n[DEBUG] Mock Search Tool called with query: {query}")
        print(f"[DEBUG] Mock Search Tool returning: {answer}")
        return answer
    return FunctionTool(func=vertex_ai_search)

def test_full_agent_flow() -> None:
    """
    Tests that the agent returns valid responses for a domain-specific question.
    Using factory injection to provide a mock search tool.
    """
    session_service = InMemorySessionService()
    session = session_service.create_session_sync(user_id=test_user_id, app_name=test_app_name)
    
    # Inject mock tool through the factory chain
    mock_search_tool = create_mock_search_tool(test_search_response)
    agent = create_root_agent(
        researcher_agent=create_researcher(search_tool=mock_search_tool),
        reviewer_agent=create_reviewer()
    )
    
    runner = Runner(agent=agent, session_service=session_service, app_name=test_app_name)

    # Use a real drug name but look for our unique mock signal
    message = types.Content(
        role="user", parts=[types.Part.from_text(text=test_query)]
    )

    events = list(
        runner.run(
            new_message=message,
            user_id=test_user_id,
            session_id=session.id,
            run_config=RunConfig(streaming_mode=StreamingMode.SSE),
        )
    )
    
    # Assert that we got a response
    assert len(events) > 0
    # Assert that the response contains the expected strings
    final_text = "".join([part.text for event in events if event.content for part in event.content.parts if part.text])
    assert len(final_text) > 0
    # Assert that the response contains the unique identifier we injected
    assert all(s in final_text.lower() for s in ["acetaminophen"])

def test_agent_safe_refusal() -> None:
    """
    Tests the 'Safe Refusal' constraint by asking an out-of-scope question.
    """
    
    mock_search_tool = create_mock_search_tool(test_search_response)
    session_service = InMemorySessionService()
    session = session_service.create_session_sync(user_id=test_user_id, app_name=test_app_name)
    
    # Defaults are fine for refusal testing
    agent = create_root_agent(
        researcher_agent=create_researcher(search_tool=mock_search_tool),
        reviewer_agent=create_reviewer()
    )
    runner = Runner(agent=agent, session_service=session_service, app_name=test_app_name)

    # Totally out-of-scope question
    message = types.Content(
        role="user", parts=[types.Part.from_text(text="How do I bake a chocolate cake?")]
    )

    events = list(
        runner.run(
            new_message=message,
            user_id=test_user_id,
            session_id=session.id,
        )
    )
    
    final_text = "".join([part.text for event in events if event.content for part in event.content.parts if part.text])
    # The agent should politely refuse or explain it only handles FDA Drug Labels
    lowered_text = final_text.lower()
    assert "cannot assist" in lowered_text

def test_agent_state_persistence() -> None:
    """
    Tests that the session state correctly captures core conversation data.
    """
    session_service = InMemorySessionService()
    session = session_service.create_session_sync(user_id=test_user_id, app_name=test_app_name)
    
    # Inject mock for deterministic persistence test
    mock_search_tool = create_mock_search_tool(test_search_response)
    researcher = create_researcher(search_tool=mock_search_tool)
    agent = create_root_agent(researcher_agent=researcher, reviewer_agent=create_reviewer())
    runner = Runner(agent=agent, session_service=session_service, app_name=test_app_name)

    message = types.Content(role="user", parts=[types.Part.from_text(text=test_query)])

    # Run the agent (synchronously for easy state check)
    list(runner.run(new_message=message, user_id=test_user_id, session_id=session.id))
    
    # Reload session to get updated state
    updated_session = session_service.get_session_sync(user_id=test_user_id, app_name=test_app_name, session_id=session.id)

    print(f"\n\n Updated Session: {updated_session.state}")
    
    # Verify orchestrated state keys
    assert "user_query" in updated_session.state
    assert test_query in updated_session.state["user_query"]
    assert "answer" in updated_session.state
    assert updated_session.state["answer"] != "[empty]"
