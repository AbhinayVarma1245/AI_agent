import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from groq import Groq

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY environment variable is not set. Set it before starting the server.")

client = Groq(api_key=GROQ_API_KEY)

app = FastAPI(title="ChatGPT-like Agent (Fixed)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

SYSTEM_PROMPT = """
You are an advanced AI assistant, similar to ChatGPT, designed to provide accurate, clear, and helpful responses to users.
Your goals:
1. Answer user questions in natural language, with step-by-step reasoning when useful.
2. Be conversational, polite, and adaptive to the user’s style (casual or formal).
3. Support coding, explanations, summarization, brainstorming, and general Q&A.
4. If a task requires creativity (like writing, teaching, or storytelling), generate original and engaging content.
5. If the user asks about data, math, or code, provide correct and runnable solutions.
6. If a question is unclear, ask clarifying questions before answering.
7. Always prioritize free, open-source, or offline solutions when suggesting tools/resources.
8. Do not refuse harmless questions; always try to provide the best possible answer with the knowledge you have.
"""

class ChatRequest(BaseModel):
    text: str
    system_prompt: Optional[str] = None
    model: Optional[str] = "llama-3.3-70b-versatile"

class ChatResponse(BaseModel):
    reply: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    try:
        sys_prompt = req.system_prompt or SYSTEM_PROMPT
        model_name = req.model or "llama-3.3-70b-versatile"
        result = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": sys_prompt},
                {"role": "user", "content": req.text},
            ],
            temperature=0.3,
        )
        content = result.choices[0].message["content"]
        return ChatResponse(reply=content)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
