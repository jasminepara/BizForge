import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL")

def generate_brand_names(industry: str, tone: str):
    prompt = f"""
    Generate 5 creative brand names for a business in the {industry} industry.
    The brand tone should be {tone}.
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are BizForge, an expert branding assistant."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content
