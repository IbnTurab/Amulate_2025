from pydantic import BaseModel

# MOCK CALENDAR 
# -----------------------------
calendar_events = []

# -----------------------------
# INPUT SCHEMA
# -----------------------------
class PlannerInput(BaseModel):
    prompt: str


class CalendarEvent(BaseModel):
    title: str
    start_time: str
    end_time: str
    priority: int

class Prompt(BaseModel) :
    message : str
