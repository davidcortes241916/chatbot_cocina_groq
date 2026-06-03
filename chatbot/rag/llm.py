import requests
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("CHAT_BOT_API_KEY")
)

def call_llm(prompt):
    response= client.chat.completions.create(
        model= "llama-3.3-70b-versatile",
        messages= [
            {
                "role": "system",
                "content": prompt
            }
        ],
        temperature= 0.7
    )

    return response.choices[0].message.content