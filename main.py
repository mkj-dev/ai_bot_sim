from llm import LLM
from agents import Agent, think
from logger import EventLog

is_running = True
llm = LLM()
agent_1 = Agent("John", "A sneaky detective who speaks briefly.")
agent_2 = Agent("Kathlu", "A mysterious spy from space.")
log = EventLog()

while is_running:
    
    prompt = input("Your prompt: ")
    log.write("user_message", text=prompt)
    reply = think(agent_1, prompt, llm)
    reply_2 = think(agent_2, prompt, llm)
    print(f"{agent_1.name}: {reply.get('text', '...')}")
    print(f"{agent_2.name}: {reply_2.get('text', '...')}")
    log.write("say", speaker=agent_1.name, text=reply.get("text"), mood=reply.get("mood"))
    log.write("say", speaker=agent_2.name, text=reply_2.get("text"), mood=reply_2.get("mood"))

    want_more = True
    while want_more:
        prompt = input("Type 'enter' to continue or 'quit' to exit:\n")
        if prompt == 'quit':
            want_more = False
            is_running = False
            break
        elif prompt == 'enter':
            break
        else:
            continue