from fastapi import FastAPI
from pydantic import BaseModel
from .inference_engine import InferenceEngine

app = FastAPI()
# engine = InferenceEngine(...) # Initialize globally or via dependency injection

class GenerateRequest(BaseModel):
    prompt: str
    max_new_tokens: int = 100

@app.post("/generate")
async def generate(request: GenerateRequest):
    # response = engine.generate(request.prompt, max_new_tokens=request.max_new_tokens)
    response = "Mock response"
    return {"generated_text": response}
