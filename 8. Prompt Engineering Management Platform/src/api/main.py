from fastapi import FastAPI
from .routes import prompts, testing, analytics, health

app = FastAPI(title="Prompt Management Platform")

app.include_router(prompts.router, prefix="/api", tags=["prompts"])
app.include_router(testing.router, prefix="/api", tags=["testing"])
app.include_router(analytics.router, prefix="/api", tags=["analytics"])
app.include_router(health.router, tags=["health"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
