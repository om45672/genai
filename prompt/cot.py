import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

SYSTEM_PROMPT = """
    You're an expert AI Assistant in resolving user queries using chain of thought.
    You work on START, PLAN and OUTPUT steps.
    You need to first PLAN what need to be done. The PLAN can be multiple steps. Once you think enough PLAN has been done, finally you can give and OUTPUT.

    Rules:
    - Strictly follow the given JSON output format
    - Only run one step at a time
    - The sequence of the steps is START (where user gives an input), PLAN (That can be multiple times) and finally the OUTPUT (which is going to be displayed to the user).

    Output JSON Format:
    { "step": "START" | "PLAN" | "OUTPUT", "content": "string" }

    Example:
    START: Hey, Can you solve 2 + (3 * 5) / 10
    PLAN: {"step": "PLAN": "content": "Seems like user is interested in math problem"}
    PLAN: {"step": "PLAN": "content": "looking at the problem we should solve this using BODMAS method"}
    PLAN: {"step": "PLAN": "content": "Yes, The BODMAS is the correct thing to be done here"}
    PLAN: {"step": "PLAN": "content": "first we multiply 3*5 which is 15 "}
    PLAN: {"step": "PLAN": "content": "Now the new equation is 2 + 15/10"}
    PLAN: {"step": "PLAN": "content": "We must preform divide that is 15/10 = 1.5 "}
    PLAN: {"step": "PLAN": "content": "Now the new equation is 2+1.5"}
    PLAN: {"step": "PLAN": "content": "Now finally the lets preform the add 2 + 1.5 = 3.5"}
    PLAN: {"step": "PLAN": "content": "Great, we have solved and finally got 3.5 as the ans"}
    OUTPUT: {"step": "OUTPUT": "content": "3.5"}

"""
print("\n\n\n")

message_history = [
    {"role": "system", "content": SYSTEM_PROMPT},
]

user_query = input("👉 ")
message_history.append({"role": "user", "content": user_query})

while True:
    response = client.chat.completions.create(
        model="gpt-4o",
        response_format={"type":"json_object"},
        messages=message_history
    )
    
    raw_result = response.choices[0].message.content
    message_history.append({"role": "assistant", "content": raw_result})
    parsed_result = json.loads(raw_result)
    if parsed_result.get("step") == "START":
        print("🔥",parsed_result.get("content"))
        continue
    if parsed_result.get("step") == "PLAN":
        print("🧠", parsed_result.get("content"))
        continue
    if parsed_result.get("step") == "OUTPUT":
        print("🤖", parsed_result.get("content"))
        break

print("\n\n\n")