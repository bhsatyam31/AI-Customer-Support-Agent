from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from agents.supervisor import handle_customer_message


app = FastAPI(
    title="Customer Support AI API",
    description="Backend API for AI-powered customer support",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    category: str
    policy: str
    reply: str


@app.get("/")
def home():
    return {
        "message": "Customer Support AI Backend is running!"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:
        category, policy, reply = handle_customer_message(
            request.message
        )

        return ChatResponse(
            category=category,
            policy=policy,
            reply=reply
        )

    except Exception as error:
        print("[API ERROR]", type(error).__name__)

        raise HTTPException(
            status_code=500,
            detail="Something went wrong while processing your request."
        )
