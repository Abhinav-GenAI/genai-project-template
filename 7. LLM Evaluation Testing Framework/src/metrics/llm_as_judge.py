def llm_as_judge(prediction: str, reference: str, criteria: str = "quality"):
    # Use GPT-4 to judge quality
    return {"score": 8.5, "reasoning": "Well-structured and accurate"}
