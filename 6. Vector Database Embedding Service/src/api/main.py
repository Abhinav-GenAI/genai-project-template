from fastapi import FastAPI
from .routes import embed, search, index, health

app = FastAPI(title="Vector DB Service", version="1.0.0")

app.include_router(embed.router, prefix="/api", tags=["embed"])
app.include_router(search.router, prefix="/api", tags=["search"])
app.include_router(index.router, prefix="/api", tags=["index"])
app.include_router(health.router, tags=["health"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
