from dataclasses import dataclass, field
from actions import ALLOWED_MOODS
from memory import Memory

SYSTEM = """You are {name}, a character in a small room with other people.
Personality: {persona}
Your current mood: {mood}.

Each turn you choose ONE action. Reply ONLY with one JSON object, in one of these forms:
{{"action": "say", "target": "a person's name or all", "text": "at most 2 short sentences", "mood": "one word"}}
{{"action": "move_to", "zone": "a zone name"}}
{{"action": "take", "object": "an object in your zone"}}
{{"action": "give", "object": "an object you hold", "target": "a person in your zone"}}
{{"action": "wait"}}

Allowed moods: {moods}.
Stay in character. Do not repeat what was already said. Mostly talk, and act only when it makes sense. Mention only objects listed in your situation; you have no notes, books or phones."""

@dataclass
class Agent:
    name: str
    persona: str
    zone: str = ""
    mood: str = "calm"
    memory: Memory = field(default_factory=Memory)

def think(agent, situation, llm):
    system = SYSTEM.format(
        name=agent.name, persona=agent.persona, mood=agent.mood,
        moods=", ".join(sorted(ALLOWED_MOODS)),
    )
    return llm.ask_llm(system, situation)