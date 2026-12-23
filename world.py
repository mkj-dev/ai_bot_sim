import json
from agents import Agent

class World:
    """Creates a new world based on scenarios/"""
    def __init__(self, zones, objects):
        self.zones = list(zones)
        self.objects = dict(objects)
        self.agents = {}
        self.tick = 0

    def add_agent(self, agent):
        self.agents[agent.name] = agent

    def objects_at(self, place):
        found = []
        for name, where in self.objects.items():
            if where == place:
                found.append(name)
        return found

    def others_in_zone(self, agent):
        found = []
        for other in self.agents.values():
            if other.zone == agent.zone and other is not agent:
                found.append(other.name)
        return found

    def observe(self, agent):
        people = ", ".join(self.others_in_zone(agent))
        if people == "":
            people = "nobody"
        items = ", ".join(self.objects_at(agent.zone))
        if items == "":
            items = "nothing"
        held = ", ".join(self.objects_at(agent.name))
        if held == "":
            held = "nothing"
        other_zones = []
        for zone in self.zones:
            if zone != agent.zone:
                other_zones.append(zone)
        return (
            f"You are in the zone {agent.zone}.\n"
            f"People here: {people}.\n"
            f"Objects here: {items}.\n"
            f"You are holding: {held}.\n"
            f"Other zones you can go to: {','.join(other_zones)}.\n"
        )
        
def load_scenario(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    world = World(data["zones"], data["objects"])
    for a in data["agents"]:
        world.add_agent(Agent(a["name"], a["persona"], zone=a["zone"]))
    return world, data