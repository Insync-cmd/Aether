from fastapi import APIRouter, HTTPException
import traceback
from ollama import chat
from backend.models.chat_models import ChatRequest
from backend.services.ollama_service import ask_llm

router = APIRouter()


@router.post("/chat")
def chat(request: ChatRequest):
    try:
        response = ask_llm(request.message)
        return {"response": response}

    except Exception as e:
        traceback.print_exc()   # Prints the real error in the terminal
        raise HTTPException(status_code=500, detail=str(e))