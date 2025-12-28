from openai import OpenAI
from dotenv import load_dotenv
from memory import add_memory, get_memory

load_dotenv()
client = OpenAI()

SYSTEM_PROMPT = """
You are an agentic productivity assistant.

You MUST:
- Prioritize meetings and tasks
- Protect focus time
- Output valid JSON only

Respond ONLY in JSON format like:
{
  "schedule": [
    { "title": "...", "start": "...", "end": "...", "priority": 1 }
  ],
  "reasoning": "short explanation"
}
"""




def run_agent(user_message):
    memory = get_memory()
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Past context: {memory}"},
        {"role": "user", "content": user_message}
    ]

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )

    result = response.choices[0].message.content
    add_memory(user_message)
    print(result)
    return result