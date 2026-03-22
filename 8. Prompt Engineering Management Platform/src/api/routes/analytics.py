from fastapi import APIRouter

router = APIRouter()

@router.get("/analytics/usage")
async def get_usage():
    return {"total_prompts": 500, "total_tests": 150}
