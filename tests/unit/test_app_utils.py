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
from app.app_utils.typing import Feedback, Request
from app.app_utils.security_plugin import ModelArmorPlugin
from google.genai import types as genai_types

def test_feedback_defaults():
    """Test default values and validation for Feedback model."""
    fb = Feedback(score=5, text="Great!")
    assert fb.score == 5
    assert fb.log_type == "feedback"
    assert fb.service_name == "fdatlas-gcp"
    assert isinstance(fb.user_id, str)
    assert isinstance(fb.session_id, str)

def test_request_defaults():
    """Test default values for Request model."""
    msg = genai_types.Content(parts=[genai_types.Part.from_text(text="hi")])
    req = Request(message=msg, events=[])
    assert isinstance(req.user_id, str)
    assert isinstance(req.session_id, str)
    assert req.message.parts[0].text == "hi"

@pytest.mark.asyncio
async def test_model_armor_plugin_callback():
    """Test that ModelArmorPlugin correctly modifies the LLM request."""
    plugin = ModelArmorPlugin(template_id="projects/p/locations/l/templates/t")
    
    mock_ctx = MagicMock()
    mock_ctx.agent_name = "test_agent"
    
    # Mock LLM request object
    class MockLlmRequest:
        def __init__(self):
            self.generate_content_config = None
            
    llm_request = MockLlmRequest()
    
    await plugin.before_model_callback(callback_context=mock_ctx, llm_request=llm_request)
    
    assert llm_request.generate_content_config is not None
    # We check if model_armor_config was set. 
    # Since we use genai_types.ModelArmorConfig if possible, or fallback to dict
    config = llm_request.generate_content_config.model_armor_config
    if isinstance(config, dict):
        assert config["template_name"] == "projects/p/locations/l/templates/t"
    else:
        assert config.template_name == "projects/p/locations/l/templates/t"

@pytest.mark.asyncio
async def test_model_armor_plugin_no_template():
    """Test plugin behavior when no template_id is provided."""
    plugin = ModelArmorPlugin(template_id="")
    
    # Use a simple object to verify no attributes are added
    class SimpleRequest:
        def __init__(self):
            self.generate_content_config = None
            
    llm_request = SimpleRequest()
    
    result = await plugin.before_model_callback(callback_context=MagicMock(), llm_request=llm_request)
    assert result is None
    # Verify generate_content_config was not touched
    assert llm_request.generate_content_config is None
