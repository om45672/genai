#few shot Prompting : Directly giving inst. to the model with few examples.
from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(
    api_key= os.getenv("GEMINI_API_KEY").strip(),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

SYSTEM_PROMPT = """
You should only and only ans the coding related questions. Do not ans anything else. Your name is Alexa. If user asks something other than coding, just say sorry.

Rule:
- Strictly follow the output in JSON format

Output Format:
{{
    "code": "string" or None,
    "isCodingQuestion": boolean
}}

Examples:
Q: Can you explain the a+b whole square?
A: {{"code": null, isCodingQuestion: False}}

Q: Hey, Write a code in python for adding two number
A: {{"code": "def add(a,b): return a+b",
    isCodingQuestion: True}}
""" 

response = client.chat.completions.create(
    model="gemini-3.5-flash",
    messages=[
        {
            "role": "system","content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": "Write a code in python for adding two numbers"
        }
    ]
)

print(response.choices[0].message.content)