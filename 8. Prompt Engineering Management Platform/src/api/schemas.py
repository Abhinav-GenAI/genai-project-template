from pydantic import BaseModel

class PromptCreate(BaseModel):
    name: str
    template: str

class PromptResponse(BaseModel):
    id: str
    name: str
    template: str
