from fastapi import FastAPI
from models import Prompt, CalendarEvent
from openai import OpenAI
from dotenv import load_dotenv
from models import calendar_events
import json

app = FastAPI()

load_dotenv()
client = OpenAI()

# ---------------- MEMORY ----------------
chat_memory = []

# ---------------- SYSTEM PROMPT ----------------
SYSTEM_PROMPT = """
You are a scheduling and prioritization agent.

You receive a user's description of meetings and tasks in natural language.

Your job:
- Extract ALL meetings and tasks mentioned
- Prioritize them based on:
  1. Deadline urgency
  2. Importance of people involved
  3. External impact
- Make a prioritized list and give reasonings behind why you arranged it as such and suggestions

STRICT RULES:
- Output ONLY valid JSON
- Do NOT add explanations outside JSON
- Do NOT drop any task or meeting
- Include stricly exclusively only three fields which contains the entire response of the AI, called 
'message', another field reason which stores the reasoning behind why the schedule
is made as such called 'reason', and suggestions for how to manage the work, what jobs can
be dropped or done another day in a field called 'suggestions'

OUTPUT FORMAT (must match exactly):
{
    "message" : "Plan for the day",
    "reason" : "reasons why it modelled the schedule as such",
    "suggestions" : "All suggestions",
   "calendar": [
    { "title": "Appropriate name of the task", "start": "suggest appropriate time for it", 
    "end": "suggest approirately", "priority": "assing priorities according to which work should be done
    first and so on as an int" }
  ]
}
"""

@app.post('/schedule')
def set_schedule(prompt : Prompt) :
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": f"""{prompt.message}"""
            }
        ]
    )
    parsed = json.loads(response.choices[0].message.content) 
    pass_schedule(parsed)
    return response.choices[0].message.content


    

def get_schedule() :
    '''Returns the already existing schedule in calendar'''

  #  return calendar_events


def pass_schedule(data : json) :
    for event in data["calendar"]:
        calendar_events.append(
            CalendarEvent(
                title=event["title"],
                start=event["start"],
                end=event["end"],
                priority=event["priority"]
            )
        )
    return calendar_events

