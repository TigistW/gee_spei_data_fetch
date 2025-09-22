from fastapi import APIRouter, HTTPException
router = APIRouter()
@router.get("/health")
def health_check():
    """
    Simple health check endpoint to verify the API is running.
    """
    return {"status": "ok"}