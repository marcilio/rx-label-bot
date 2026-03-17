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
import pytest
from unittest.mock import MagicMock, patch, AsyncMock
from google.adk.tools import ToolContext
import app.tools
from app.tools import set_state_variable, search_drug_labels_with_fallback

def setup_function():
    """Reset the module-level cache before each test."""
    app.tools._PRIMARY_SEARCH_TOOL = None
    app.tools._FALLBACK_SEARCH_TOOL = None

def test_set_state_variable():
    """Tests that set_state_variable correctly updates the tool_context state."""
    mock_context = MagicMock(spec=ToolContext)
    mock_context.state = {}
    
    var_name = "test_var"
    var_value = "hello_world"
    
    result = set_state_variable(mock_context, var_name, var_value)
    
    # Check state was updated
    assert mock_context.state[var_name] == var_value
    # Check return message
    assert var_name in result
    assert var_value in result

@pytest.mark.asyncio
@patch("app.tools.DiscoveryEngineSearchTool")
@patch("app.tools.GoogleSearchAgentTool")
@patch("app.tools.create_google_search_agent")
async def test_search_drug_labels_primary_success(
    mock_create_agent,
    mock_google_tool_class,
    mock_vertex_tool_class
):
    """Tests that the function returns results from Vertex AI if available and doesn't call fallback."""
    mock_context = MagicMock(spec=ToolContext)
    query = "test query"
    test_result = {"status": "success", "results": [{"url": "http://test.com", "content": "test content"}]}
    
    # Setup Vertex Tool Mock
    mock_vertex_instance = MagicMock()
    mock_vertex_instance.run_async = AsyncMock(return_value=test_result)
    mock_vertex_tool_class.return_value = mock_vertex_instance

    # SETUP Google Tool Mock (should NOT be called)
    mock_google_instance = MagicMock()
    mock_google_instance.run_async = AsyncMock()
    mock_google_tool_class.return_value = mock_google_instance

    result = await search_drug_labels_with_fallback(query, mock_context)

    # Verify
    assert "test content" in result
    assert "http://test.com" in result
    mock_vertex_instance.run_async.assert_called_once()
    mock_google_instance.run_async.assert_not_called()

@pytest.mark.asyncio
@patch("app.tools.DiscoveryEngineSearchTool")
@patch("app.tools.GoogleSearchAgentTool")
@patch("app.tools.create_google_search_agent")
async def test_search_drug_labels_fallback_on_empty(
    mock_create_agent,
    mock_google_tool_class,
    mock_vertex_tool_class
):
    """Tests that the function triggers fallback if Vertex AI returns empty results."""
    mock_context = MagicMock(spec=ToolContext)
    query = "test query"
    
    # Vertex returns empty
    mock_vertex_instance = MagicMock()
    mock_vertex_instance.run_async = AsyncMock(return_value={"status": "success", "results": []})
    mock_vertex_tool_class.return_value = mock_vertex_instance

    # Google fallback returns success
    mock_google_instance = MagicMock()
    mock_google_instance.run_async = AsyncMock(return_value="Google Result")
    mock_google_tool_class.return_value = mock_google_instance

    result = await search_drug_labels_with_fallback(query, mock_context)

    # Verify
    assert result == "Google Result"
    mock_vertex_instance.run_async.assert_called_once()
    mock_google_instance.run_async.assert_called_once()

@pytest.mark.asyncio
@patch("app.tools.DiscoveryEngineSearchTool")
@patch("app.tools.GoogleSearchAgentTool")
@patch("app.tools.create_google_search_agent")
async def test_search_drug_labels_fallback_on_exception(
    mock_create_agent,
    mock_google_tool_class,
    mock_vertex_tool_class
):
    """Tests that the function triggers fallback if Vertex AI raises an exception."""
    mock_context = MagicMock(spec=ToolContext)
    query = "test query"
    
    # Vertex raises error
    mock_vertex_instance = MagicMock()
    mock_vertex_instance.run_async = AsyncMock(side_effect=Exception("API Error"))
    mock_vertex_tool_class.return_value = mock_vertex_instance

    # Google fallback returns success
    mock_google_instance = MagicMock()
    mock_google_instance.run_async = AsyncMock(return_value="Google Result After Fail")
    mock_google_tool_class.return_value = mock_google_instance

    result = await search_drug_labels_with_fallback(query, mock_context)

    # Verify
    assert result == "Google Result After Fail"
    mock_vertex_instance.run_async.assert_called_once()
    mock_google_instance.run_async.assert_called_once()

@pytest.mark.asyncio
@patch("app.tools.DiscoveryEngineSearchTool")
@patch("app.tools.GoogleSearchAgentTool")
@patch("app.tools.create_google_search_agent")
async def test_search_drug_labels_both_fail(
    mock_create_agent,
    mock_google_tool_class,
    mock_vertex_tool_class
):
    """Tests that the function returns error message if both primary and fallback fail."""
    mock_context = MagicMock(spec=ToolContext)
    query = "test query"
    
    # Vertex fails
    mock_vertex_instance = MagicMock()
    mock_vertex_instance.run_async = AsyncMock(side_effect=Exception("Primary Fail"))
    mock_vertex_tool_class.return_value = mock_vertex_instance

    # Google also fails
    mock_google_instance = MagicMock()
    mock_google_instance.run_async = AsyncMock(side_effect=Exception("Fallback Fail"))
    mock_google_tool_class.return_value = mock_google_instance

    result = await search_drug_labels_with_fallback(query, mock_context)

    # Verify
    assert "All search engines are currently unavailable" in result
    mock_vertex_instance.run_async.assert_called_once()
    mock_google_instance.run_async.assert_called_once()
