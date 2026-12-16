import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx

app = FastAPI(
    title="FastAPI + Ollama (qwen2.5-coder:3b)",
    description="A tiny API that forwards your prompt to an Ollama model running in another container."
)

# 🎯 The shape of the JSON payload we expect
class PromptRequest(BaseModel):
    prompt: str

# Helper: call the Ollama HTTP API
async def query_ollama(prompt: str) -> str:
    ollama_url = os.getenv("OLLAMA_URL", "http://ollama:11434/api/chat")
    payload = {
        "model": "qwen2.5-coder:3b",
        "messages": [{"role": "user", "content": prompt}],
        "stream": False
    }
    async with httpx.AsyncClient() as client:
        response = await client.post(ollama_url, json=payload, timeout=30.0)
        if response.status_code != 200:
            raise HTTPException(status_code=502, detail="Ollama service error")
        data = response.json()
        # Ollama returns a list of messages; the first is the answer
        return data.get("message", {}).get("content", "")

@app.post("/chat")
async def chat(req: PromptRequest):
    """
    Send a prompt to the qwen2.5-coder model and get the response.
    """
    answer = await query_ollama(req.prompt)
    return {"response": answer}