from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

response = client.responses.create(
    model="gpt-4o-mini",
    input="Hello, I am Om Patel. Nice to meet you!"
)
print(response.output_text)