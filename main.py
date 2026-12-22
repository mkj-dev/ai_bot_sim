from llm import LLM
from agents import Agent, think
from logger import EventLog

llm = LLM()
agent_1 = Agent("John", "A sneaky detective who speaks briefly.")
log = EventLog()

prompt = "Introduce yourself."
log.write("user_message", text=prompt)

reply = think(agent_1, prompt, llm)
print(f"{agent_1.name}: {reply.get('text', '...')}")
log.write("say", speaker=agent_1.name, text=reply.get("text"), mood=reply.get("mood"))