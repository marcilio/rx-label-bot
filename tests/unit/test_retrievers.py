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
from unittest.mock import patch, MagicMock
from app.retrievers import create_search_tool

def test_create_search_tool_mock():
    """Test that it returns a mock function when INTEGRATION_TEST is TRUE."""
    with patch.dict(os.environ, {"INTEGRATION_TEST": "TRUE"}):
        tool = create_search_tool("dummy/path")
        assert callable(tool)
        assert tool("hello") == "Mock search result for testing purposes."

@patch("app.retrievers.VertexAiSearchTool")
def test_create_search_tool_real(mock_vertex_tool):
    """Test that it returns VertexAiSearchTool when INTEGRATION_TEST is not TRUE."""
    with patch.dict(os.environ, {"INTEGRATION_TEST": ""}):
        create_search_tool("dummy/path")
        mock_vertex_tool.assert_called_once_with(data_store_id="dummy/path")
