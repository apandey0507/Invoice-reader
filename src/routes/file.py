from fastapi import APIRouter

router = APIRouter(prefix="/file", tags=["Files"])

@router.get("/")
def list_items():
    return [{"id": 1, "name": "First Item"}]
