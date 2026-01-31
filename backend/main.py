from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from groq import Groq
import os

# Load env variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
print("GROQ KEY LOADED:", api_key is not None)

client = Groq(api_key=api_key)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------- MODELS --------------------

class GenerateRequest(BaseModel):
    type: str
    industry: str
    tone: str

class ChatRequest(BaseModel):
    message: str
    industry: str
    tone: str

# -------------------- GENERATOR --------------------

@app.post("/generate")
def generate(data: GenerateRequest):
    try:
        if data.type == "brand":
            prompt = f"""
You are BizForge, a professional branding expert.

Industry: {data.industry}
Tone: {data.tone}

Generate 5 unique brand names.

For EACH brand name:
- Provide the name
- Add a short one-line explanation
explaining why it fits the industry
and reflects the tone.

Format as a numbered list.
"""

        elif data.type == "tagline":
            prompt = f"""
Generate 5 catchy and memorable taglines
for a {data.industry} brand
with a {data.tone} tone.
"""

        elif data.type == "description":
            prompt = f"""
Write a professional brand description
for a company in the {data.industry} industry.
The tone should be {data.tone},
clear, engaging, and business-ready.
"""

        elif data.type == "logo":
            prompt = f"""
You are BizForge, a professional brand designer.

Industry: {data.industry}
Tone: {data.tone}

Create a detailed logo design prompt suitable for AI image generation.

Include:
- Logo style (modern, minimal, bold, etc.)
- Recommended color palette
- Symbols or icons relevant to the industry
- Brand emotion the logo should convey

Return ONE well-structured prompt
ready for tools like Stable Diffusion or DALL·E.
"""

        else:
            return {"status": "error", "output": "Invalid generation type"}

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )

        return {
            "status": "success",
            "type": data.type,
            "output": response.choices[0].message.content
        }

    except Exception as e:
        return {"status": "error", "output": str(e)}

# -------------------- GRANITE-STYLE CHATBOT --------------------

@app.post("/chat")
def chat(data: ChatRequest):
    try:
        system_prompt = f"""
You are BizForge AI Brand Consultant,
designed using IBM Granite-style reasoning.

Your role:
- Act as a senior brand strategist
- Provide logical explanations
- Suggest improvements
- Compare branding options
- Be professional and concise

Context:
Industry: {data.industry}
Tone: {data.tone}
"""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": data.message}
            ]
        )

        return {
            "status": "success",
            "reply": response.choices[0].message.content
        }

    except Exception as e:
        return {"status": "error", "reply": str(e)}
