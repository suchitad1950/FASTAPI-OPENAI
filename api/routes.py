from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from openai_client.client import OpenAIClient

router = APIRouter()
openai_client = OpenAIClient()

class PromptRequest(BaseModel):
    prompt: str
    max_tokens: Optional[int] = 1000
    temperature: Optional[float] = 0.7

class PromptResponse(BaseModel):
    response: str
    status: str

@router.post("/generate", response_model=PromptResponse)
async def generate_response(request: PromptRequest):
    try:
        response = await openai_client.generate_response(
            prompt=request.prompt,
            max_tokens=request.max_tokens,
            temperature=request.temperature
        )
        return PromptResponse(
            response=response,
            status="success"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error generating response: {str(e)}"
        )

@router.get("/health")
async def health_check():
    return {"status": "healthy"}
