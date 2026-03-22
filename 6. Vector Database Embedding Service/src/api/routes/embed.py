from fastapi import APIRouter
from ..schemas import EmbedRequest, EmbedResponse

router = APIRouter()

@router.post("/embed", response_model=EmbedResponse)
async def embed_texts(request: EmbedRequest):
    """Generate embeddings for texts."""
    # Mock response
    embeddings = [[0.1] * 384 for _ in request.texts]
    return EmbedResponse(embeddings=embeddings)
