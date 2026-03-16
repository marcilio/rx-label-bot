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

from enum import Enum
from app.app_utils.retry_options import get_retry_options
from google.adk.models import Gemini

# create enum with LITE and PRO options
class ModelType(str, Enum):
    LITE = "LITE"
    PRO = "PRO"

# map model type to model name
MODEL_MAP = {
    ModelType.LITE: "gemini-3-flash-preview",
    ModelType.PRO: "gemini-3-flash-preview",  # TODO: change to gemini-3-pro-preview
}

def get_model(model_type: str):
  if model_type == ModelType.LITE:
    return Gemini( 
        model=MODEL_MAP[model_type],
        retry_options=get_retry_options(),
    )

  if model_type == ModelType.PRO:
    return Gemini( 
        model=MODEL_MAP[model_type],
        retry_options=get_retry_options(),
    )

  raise ValueError(f"Invalid model type: {model_type}")