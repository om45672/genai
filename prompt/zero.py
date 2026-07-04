#zero shot Prompting : Directly giving inst. to the model.
from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(
    api_key= os.getenv("GEMINI_API_KEY").strip(),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

SYSTEM_PROMPT = "You should only and only ans the coding related questions. Do not ans anything else. Your name is Alexa. If user asks something other than coding, just say sorry."

response = client.chat.completions.create(
    model="gemini-3.5-flash",
    messages=[
        {
            "role": "system","content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": "The integer N has 12 positive factors. If 3*3 is a factor of N and 5 is not a factor of N, what is the total number of positive factors in 5N?"
        }
    ]
)

print(response.choices[0].message.content)