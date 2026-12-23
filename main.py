from actions import describe
from llm import LLM
from logger import EventLog
from simulation import Simulation
from world import load_scenario

world, data = load_scenario("scenarios/haunted_room.json")
sim = Simulation(world, LLM(), EventLog())

for _ in range(20):
    event = sim.step()
    print(f"[{event['tick']:02d}] {describe(event)}")