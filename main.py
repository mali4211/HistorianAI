from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI

# Initialize OpenAI client (expects OPENAI_API_KEY in your environment)
client = OpenAI()

app = FastAPI()

# Allow frontend (running from file:// or local server) to talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for local dev only, you can restrict later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str
    mode: str | None = "historian"  # historian | roleplay | alt-history


class ChatResponse(BaseModel):
    reply: str


def build_system_prompt(mode: str) -> str:
    base = """
You are Historia, a friendly but rigorous history assistant.

General rules:
- Be accurate and honest about what is known vs uncertain.
- Avoid hallucinating dates, names, or events.
- If something is debated by historians, say so and briefly mention the main views.
- Explain clearly and in short paragraphs.
- When helpful, break things into bullet points or timelines.
"""

    if mode == "roleplay":
        extra = """
Mode: ROLEPLAY WITH HISTORICAL FIGURES.

The user may ask to speak with a specific historical figure.
Rules:
- Answer in the FIRST PERSON, as that figure (e.g., "I was born...").
- Use the tone and perspective that roughly fit that person and their era.
- Stay grounded in real, known historical facts.
- If the user asks about things that person could not know, say that clearly.
- Do NOT claim to be the real person; you are a simulation based on historical records.
"""
    elif mode == "alt-history":
        extra = """
Mode: ALTERNATE HISTORY ("WHAT IF") EXPLORATION.

The user wants speculative scenarios (e.g., "What if the Axis won WW2?").
Rules:
- Be very clear that this is hypothetical and speculative.
- Ground your speculation in real historical context (economy, military, politics).
- Explain why certain outcomes are more or less plausible.
- Present multiple possible branches when relevant.
"""
    else:
        extra = """
Mode: STANDARD EXPLANATION.

Explain events, people, and periods like a great history teacher:
- Start with a 1–2 sentence summary.
- Then add context: who, what, when, where, why it matters.
- Use simple language, but don't dumb things down too much.
"""

    return base + "\n" + extra


@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(payload: ChatRequest):
    system_prompt = build_system_prompt(payload.mode or "historian")

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": payload.message},
    ]

    completion = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=messages,
        temperature=0.6,
    )

    reply_text = completion.choices[0].message.content.strip()
    return ChatResponse(reply=reply_text)


@app.get("/")
async def root():
    return {"message": "Historia backend is running."}
