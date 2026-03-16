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

from google.adk.tools import ToolContext

def set_state_variable(tool_context: ToolContext, var_name: str, var_value: str) -> str:
    """
    Sets a specific variable in the agent's internal state.
    
    Args:
        var_name: The name of the state variable to update.
        var_value: The value to assign to that variable.
    """
    # Access the session state and update it
    tool_context.state[var_name] = var_value
    
    return f"\n\nSuccessfully set {var_name} to '{var_value}' in the session state.\n"