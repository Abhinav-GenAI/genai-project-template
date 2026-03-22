from fastapi import APIRouter

router = APIRouter()

@router.post("/prompts")
async def create_prompt(name: str, template: str):
    return {"id": "p001", "name": name, "template": template}

@router.get("/prompts/{prompt_id}")
async def get_prompt(prompt_id: str):
    return {"id": prompt_id, "template": "example"}
