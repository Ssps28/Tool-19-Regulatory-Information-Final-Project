import os
from groq import Groq

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def call_groq(prompt, temperature=0.3):
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Groq error: {e}")
        return None
    