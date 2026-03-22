from fastapi import APIRouter

router = APIRouter()

@router.post("/index/create")
async def create_index(name: str, dimension: int):
    """Create a new vector index."""
    return {"message": f"Index {name} created with dimension {dimension}"}

@router.delete("/index/{name}")
async def delete_index(name: str):
    """Delete an index."""
    return {"message": f"Index {name} deleted"}
