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
from unittest.mock import MagicMock, patch
from google.adk.tools import VertexAiSearchTool, ToolContext
from app.tools import create_vertex_ai_search_tool, set_state_variable

def test_create_vertex_ai_search_tool():
    """Tests that create_vertex_ai_search_tool returns a correctly configured tool."""
    with patch.dict(os.environ, {"DATA_STORE_ID": "test-ds", "DATA_STORE_REGION": "us-central1"}):
        # We need to mock project_id which is initialized at module load time in app/tools
        # But for this unit test, we just want to see if the env vars are used and a tool is returned
        tool = create_vertex_ai_search_tool()
        
        assert isinstance(tool, VertexAiSearchTool)
        # Check if the data_store_id contains our test-ds
        assert "test-ds" in tool.data_store_id
        assert "us-central1" in tool.data_store_id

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
