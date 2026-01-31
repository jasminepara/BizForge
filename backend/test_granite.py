import os
from dotenv import load_dotenv
from transformers import pipeline

load_dotenv()

model_name = os.getenv("IBM_MODEL")
hf_token = os.getenv("HF_API_KEY")

pipe = pipeline(
    "text-generation",
    model=model_name,
    token=hf_token
)

prompt = "Suggest a brand name for a sustainable fashion startup."
result = pipe(prompt, max_new_tokens=30)

print(result[0]["generated_text"])
