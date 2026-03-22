from fastapi import APIRouter
from ..schemas import SearchRequest, SearchResponse

router = APIRouter()

@router.post("/search", response_model=SearchResponse)
async def search_vectors(request: SearchRequest):
    """Search for similar vectors."""
    results = [{"id": i, "score": 0.9 - i*0.01} for i in range(request.k)]
    return SearchResponse(results=results)
