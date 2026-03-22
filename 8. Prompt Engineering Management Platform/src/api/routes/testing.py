from fastapi import APIRouter

router = APIRouter()

@router.post("/test/ab")
async def run_ab_test(variant_a: str, variant_b: str):
    return {"winner": "A", "confidence": 0.95}
