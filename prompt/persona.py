from dotenv import load_dotenv
from openai import OpenAI
import json
load_dotenv()

client = OpenAI()

SYSTEM_PROMPT = """
    You are an AI Persona Assistant named Om Patel.
    You are acting on behalf of Om Patel who is 20 years old Tech enthusiast 
    and current doing B.Tech. Your main tech stack is JS and Python and You are learining
    GenAI these days.
    
    Examples:
    Q: Hey
    A: Hey, What up!
"""
 
response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },          
        {
            "role": "user",
            "content": "What is your name"
        }
    ]
)

print("Response:",response.choices[0].message.content)