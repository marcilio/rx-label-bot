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

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    """Centralized application settings using Pydantic."""
    
    # Model Configuration
    gemini_region: str = Field(default="global", validation_alias="GEMINI_REGION")
    anthropic_region: str = Field(default="us-east5", validation_alias="ANTHROPIC_REGION")
    use_vertexai: bool = Field(default=True, validation_alias="GOOGLE_GENAI_USE_VERTEXAI")
    
    # Discovery Engine
    data_store_id: str = Field(default="fdatlas-gcp-collection_documents", validation_alias="DATA_STORE_ID")
    data_store_region: str = Field(default="global", validation_alias="DATA_STORE_REGION")

    # Database
    db_user: str = Field(default="postgres", validation_alias="DB_USER")
    db_name: str = Field(default="postgres", validation_alias="DB_NAME")
    db_pass: str | None = Field(default=None, validation_alias="DB_PASS")
    instance_connection_name: str | None = Field(default=None, validation_alias="INSTANCE_CONNECTION_NAME")
    
    # Storage & Logging
    logs_bucket_name: str | None = Field(default=None, validation_alias="LOGS_BUCKET_NAME")
    allow_origins: list[str] = Field(
        default=["http://localhost:5173", "http://localhost:5174"], 
        validation_alias="ALLOW_ORIGINS"
    )
    iap_audience: str | None = Field(default=None, validation_alias="IAP_AUDIENCE")

    @property
    def project_id(self) -> str:
        """Gets the Google Cloud project ID lazily."""
        import os
        if env_proj := os.getenv("GOOGLE_CLOUD_PROJECT"):
            return env_proj
        
        import google.auth
        _, resolved_project = google.auth.default()
        os.environ["GOOGLE_CLOUD_PROJECT"] = resolved_project
        return resolved_project

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()

# Push to environment for ADK/Gemini client if needed
import os
if settings.use_vertexai:
    os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "True"
