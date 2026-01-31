import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

response = client.chat.completions.create(
    model=os.getenv("GROQ_MODEL"),
    messages=[
        {"role": "system", "content": "You are BizForge, an expert branding assistant."},
        {"role": "user", "content": "Generate 3 creative brand names for an AI startup."}
    ]
)

print(response.choices[0].message.content)
