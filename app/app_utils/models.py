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
from enum import Enum
from typing import Union, Optional, Dict
from google.adk.models import LLMRegistry
from app.config import settings
from app.app_utils.retry_options import get_retry_options

class ModelType(str, Enum):
    """Tier of model capability (LITE for speed/cost, PRO for complex reasoning)."""
    LITE = "LITE"
    PRO = "PRO"

class ModelFamily(str, Enum):
    """Supported model provider families."""
    GEMINI = "gemini"
    ANTHROPIC = "anthropic"


# Model Configuration Maps
# --------------------------------------------------------------------------
# This structure defines the model names used for each family and type.
# --------------------------------------------------------------------------
MODEL_CONFIGS: Dict[ModelFamily, Dict[ModelType, str]] = {
    ModelFamily.GEMINI: {
        ModelType.LITE: "gemini-3-flash-preview",
        ModelType.PRO: "gemini-3-pro-preview",
    },
    ModelFamily.ANTHROPIC: {
        ModelType.LITE: "claude-sonnet-4-6@default",
        ModelType.PRO: "claude-sonnet-4-6@default",
    }
}

def get_model(family: Union[ModelFamily, str] = ModelFamily.ANTHROPIC, model_type: Union[ModelType, str] = ModelType.LITE, location: Optional[str] = None):
    """
    Factory function that returns an initialized LLM instance.
    
    This function leverages ADK's LLMRegistry to automatically resolve the correct 
    provider class (Gemini, Claude, LiteLlm, etc.) based on the mapped model name.
    
    Args:
        family: The provider family (GEMINI or ANTHROPIC). Defaults to ANTHROPIC.
        model_type: The tier of model capability (LITE or PRO). Defaults to LITE.
        location: Optional location override for the model (e.g. us-east5 or us-central1).
        
    Returns:
        An instance of a BaseLlm subclass configured with retry options.
    """
    # 1. Standardize ModelFamily
    if isinstance(family, str):
        try:
            family = ModelFamily(family.lower())
        except ValueError:
            raise ValueError(f"Invalid model family: '{family}'. Supported: {[f.value for f in ModelFamily]}")

    # 2. Standardize ModelType
    if isinstance(model_type, str):
        try:
            model_type = ModelType(model_type.upper())
        except ValueError:
            raise ValueError(f"Invalid model type: '{model_type}'. Expected 'LITE' or 'PRO'.")

    # 3. Retrieve model name from configuration maps
    family_config = MODEL_CONFIGS.get(family)
    if not family_config:
        raise ValueError(f"No configuration found for model family: {family}")
        
    model_name = family_config.get(model_type)
    if not model_name:
        raise ValueError(f"No model name configured for family {family} and type {model_type}")

    # 4. Resolve location dynamically using centralized settings
    if family == ModelFamily.GEMINI:
        resolved_location = location or settings.gemini_region
    elif family == ModelFamily.ANTHROPIC:
        resolved_location = location or settings.anthropic_region
    else:
        resolved_location = location or "global"

    # 5. Resolve and instantiate using ADK's Registry
    try:
        model_class = LLMRegistry.resolve(model_name)
    except ValueError as e:
        raise ValueError(f"Failed to resolve model '{model_name}' for family {family}: {e}") from e

    # 6. Override GOOGLE_CLOUD_LOCATION and GOOGLE_CLOUD_PROJECT temporarily if this is Anthropic family (hack for ADK's limitations)
    old_loc = os.environ.get("GOOGLE_CLOUD_LOCATION")
    old_proj = os.environ.get("GOOGLE_CLOUD_PROJECT")
    
    if family == ModelFamily.ANTHROPIC:
        os.environ["GOOGLE_CLOUD_LOCATION"] = resolved_location
        if not old_proj:
            os.environ["GOOGLE_CLOUD_PROJECT"] = settings.project_id

    try:
        model_instance = model_class(
            model=model_name,
            location=resolved_location,
            retry_options=get_retry_options(),
        )
        if hasattr(model_instance, "_anthropic_client"):
             _ = model_instance._anthropic_client
    finally:
        if family == ModelFamily.ANTHROPIC:
            if old_loc:
                os.environ["GOOGLE_CLOUD_LOCATION"] = old_loc
            else:
                del os.environ["GOOGLE_CLOUD_LOCATION"]
            
            if old_proj:
                os.environ["GOOGLE_CLOUD_PROJECT"] = old_proj
            else:
                del os.environ["GOOGLE_CLOUD_PROJECT"]

    return model_instance