from fastapi import APIRouter
from app.app_utils.typing import Feedback
import google.auth
from google.cloud import logging as google_cloud_logging

router = APIRouter()

# Initialize logging matching template in fast_api_app
setup_logger = False
try:
    _, project_id = google.auth.default()
    logging_client = google_cloud_logging.Client()
    logger = logging_client.logger(__name__)
    setup_logger = True
except Exception:
    # Fallback or logging configuration if client fails locally
    import logging
    logger = logging.getLogger(__name__)

@router.post("/feedback")
def collect_feedback(feedback: Feedback) -> dict[str, str]:
    """Collect and log feedback (Beta endpoint)."""
    if setup_logger:
        logger.log_struct(feedback.model_dump(), severity="INFO")
    else:
        logger.info(f"Feedback: {feedback.model_dump()}")
    return {"status": "success"}
