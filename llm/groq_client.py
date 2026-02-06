import os
from dotenv import load_dotenv
from groq import Groq

# Force load .env
load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise Exception("GROQ_API_KEY not found. Check your .env file.")

client = Groq(api_key=API_KEY)

def ask(prompt):
    chat = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )
    return chat.choices[0].message.content
