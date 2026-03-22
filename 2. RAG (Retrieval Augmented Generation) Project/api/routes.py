from fastapi import APIRouter, HTTPException
from .schemas import QueryRequest, QueryResponse
# from ..src.pipeline.rag_pipeline import RAGPipeline

router = APIRouter()

@router.post("/query", response_model=QueryResponse)
async def query_rag(request: QueryRequest):
    """
    Endpoint to query the RAG pipeline.
    """
    try:
        # Mock response
        # response = pipeline.run(request.query)
        response = f"Processed query: {request.query}"
        return QueryResponse(answer=response, sources=["doc1", "doc2"])
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
