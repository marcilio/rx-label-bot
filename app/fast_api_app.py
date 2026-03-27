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

import google.auth
from fastapi import FastAPI
from google.adk.cli.fast_api import get_fast_api_app
from google.cloud import logging as google_cloud_logging
from sqlalchemy.engine import URL

from app.app_utils.telemetry import setup_telemetry
from app.app_utils.typing import Feedback

setup_telemetry()
_, project_id = google.auth.default()
logging_client = google_cloud_logging.Client()
logger = logging_client.logger(__name__)
allow_origins = (
    os.getenv("ALLOW_ORIGINS", "").split(",") 
    if os.getenv("ALLOW_ORIGINS") else ["http://localhost:5173", "http://localhost:5174"]
)

# Artifact bucket for ADK (created by Terraform, passed via env var)
logs_bucket_name = os.environ.get("LOGS_BUCKET_NAME")

AGENT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Cloud SQL session configuration
db_user = os.environ.get("DB_USER", "postgres")
db_name = os.environ.get("DB_NAME", "postgres")
db_pass = os.environ.get("DB_PASS")
instance_connection_name = os.environ.get("INSTANCE_CONNECTION_NAME")

session_service_uri = None
if instance_connection_name and db_pass:
    # Use SQLAlchemy's URL object to construct the connection string.
    # This is a safer and cleaner alternative to manual f-string interpolation
    # of credentials, which can be flagged by security scanners.
    session_service_uri = URL.create(
        drivername="postgresql+asyncpg",
        username=db_user,
        password=db_pass,
        database=db_name,
        query={"host": f"/cloudsql/{instance_connection_name}"}
    ).render_as_string(hide_password=False)

artifact_service_uri = f"gs://{logs_bucket_name}" if logs_bucket_name else None

adk_app: FastAPI = get_fast_api_app(
    agents_dir=AGENT_DIR,
    web=True,
    artifact_service_uri=artifact_service_uri,
    allow_origins=allow_origins,
    session_service_uri=session_service_uri,
    otel_to_cloud=True,
)

app = FastAPI(title="fdatlas-gcp", description="API Gateway with versioned stages")

from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=allow_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from app.app_utils.auth import verify_iap_middleware
app.middleware("http")(verify_iap_middleware)

from fastapi import Request

@app.get("/api/v1/user/me")
def get_current_user(request: Request):
    # Extracts the authenticated user's details from the IAP JWT assertion (set by middleware)
    user_info = getattr(request.state, "user", None)
    if user_info:
        email = user_info.get("email", "unknown@domain.com")
        return {"email": email, "name": user_info.get("name", "Authorized User")}
    
    # Fallback for local development when IAP is bypassed
    return {"email": "local_dev@example.com", "name": "Local Developer"}

# 1. Mount core/stable endpoints under /api/v1
app.mount("/api/v1", adk_app)

# 2. Include Beta routes (/api/v1beta)
from app.api.v1.v1beta.routes import router as beta_router
app.include_router(beta_router, prefix="/api/v1beta", tags=["Beta"])

# 3. Include Alpha routes (/api/v1alpha)
from app.api.v1.v1alpha.routes import router as alpha_router
app.include_router(alpha_router, prefix="/api/v1alpha", tags=["Alpha"])


# Main execution
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
