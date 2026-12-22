from dataclasses import dataclass

SYSTEM = """You are {name}, a character in a small room with other people.
Personality: {persona}.
Your current mood: {mood}.
Reply only with valid JSON object like this:
{{"text": "what you say, at most 2 short sentences", "mood": "your mood, one word"}}"""

@dataclass
class Agent:
    name: str
    persona: str
    mood: str = "calm"

def think(agent, situation, llm):
    system = SYSTEM.format(name=agent.name, persona=agent.persona, mood=agent.mood)
    return llm.ask_llm(system, situation)