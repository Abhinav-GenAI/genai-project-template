from fastapi import APIRouter

router = APIRouter()

@router.get("/users/{user_id}")
async def get_user(user_id: str):
    return {"user_id": user_id, "name": "John Doe"}
