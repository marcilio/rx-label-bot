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

def get_model(family: Union[ModelFamily, str] = ModelFamily.ANTHROPIC, model_type: Union[ModelType, str] = ModelType.LITE):
    """
    Factory function that returns an initialized LLM instance.
    
    This function leverages ADK's LLMRegistry to automatically resolve the correct 
    provider class (Gemini, Claude, LiteLlm, etc.) based on the mapped model name.
    
    Args:
        family: The provider family (GEMINI or ANTHROPIC). Defaults to ANTHROPIC.
        model_type: The tier of model capability (LITE or PRO). Defaults to LITE.
        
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

    # 4. Resolve and instantiate using ADK's Registry
    # This automatically handles provider classes like Gemini, Claude, and LiteLlm.
    try:
        model_class = LLMRegistry.resolve(model_name)
    except ValueError as e:
        raise ValueError(f"Failed to resolve model '{model_name}' for family {family}: {e}") from e

    return model_class(
        model=model_name,
        retry_options=get_retry_options(),
    )