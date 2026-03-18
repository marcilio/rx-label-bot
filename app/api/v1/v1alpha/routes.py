from fastapi import APIRouter

router = APIRouter()

@router.get("/report")
def get_report() -> str:
    """Alpha API for report generation."""
    return "Report API under construction"
