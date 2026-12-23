from actions import apply, describe, validate
from agents import think


class Simulation:
    def __init__(self, world, llm, log):
        self.world = world
        self.llm = llm
        self.log = log
        self.order = list(world.agents)
        self.last_event = None
        self.recent_actors = []
        self.last_turn = {}
        self.turn = 0

    def pick_next(self):
        last = self.last_event

        # Candidates: everyone except the bot that has just acted.
        names = []
        for name in self.order:
            if last is None or name != last["actor"]:
                names.append(name)

        # If someone was spoken to directly, they answer (unless they spoke very recently).
        if last is not None and last["action"] == "say" and last["target"] in names:
            if last["target"] not in self.recent_actors[-2:]:
                return self.world.agents[last["target"]]

        # Otherwise: the bot that has waited the longest.
        best_name = names[0]
        for name in names:
            if self.last_turn.get(name, -1) < self.last_turn.get(best_name, -1):
                best_name = name
        return self.world.agents[best_name]

    def step(self):
        agent = self.pick_next()
        situation = (
            f"{self.world.observe(agent)}\n\n"
            f"What you remember (oldest first):\n{agent.memory.as_text()}\n\n"
            "What do you do now?"
        )
        ai_response = think(agent, situation, self.llm)
        action = validate(ai_response, agent, self.world)
        event = apply(action, agent, self.world)

        self.turn += 1
        self.world.tick = self.turn
        event["tick"] = self.turn
        self.log.write("action", **event)

        text = describe(event)
        for other in self.world.agents.values():
            if other.zone == agent.zone:  # the actor and everyone in the same zone
                other.memory.add(text)

        self.last_event = event
        self.recent_actors.append(agent.name)
        self.last_turn[agent.name] = self.turn
        return event