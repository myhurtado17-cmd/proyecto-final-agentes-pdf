import os
from google import genai

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

try:
    response = client.models.generate_content(
        model="gemini-1.0-pro",
        contents="Hola, responde OK"
    )
    print("FUNCIONA:", response.text)

except Exception as e:
    print("ERROR:", e)