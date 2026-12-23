ALLOWED_MOODS = {"calm", "curious", "amused", "bored", "annoyed", "scared", "thoughtful"}

def reject(reason):
    return {"action": "wait", "rejected": reason}

def pick_mood(ai_response, agent):
    mood = str(ai_response.get("mood", ""))
    if mood in ALLOWED_MOODS:
        return mood
    return agent.mood

def validate(ai_response, agent, world):
    if not isinstance(ai_response, dict) or "error" in ai_response:
        return reject("model gave no valid JSON")
    act = str(ai_response.get("action",""))
    mood = pick_mood(ai_response, agent)

    if act == "say":
        text = str(ai_response.get("text", "")).strip()
        if not text:
            return reject("empty text")
        target = str(ai_response.get("target", "all"))
        if target not in world.agents or target == agent.name:
            target = "all"
        return {"action": "say", "target": target, "text": text[:400], "mood": mood}

    if act == "move_to":
        zone = str(ai_response.get("zone", ""))
        if zone not in world.zones:
            return reject("no such zone")
        return {"action": "move_to", "zone": zone, "mood": mood}

    if act == "take":
        obj = str(ai_response.get("object", ""))
        if world.objects.get(obj) != agent.zone:
            return reject("object is not here")
        return {"action": "take", "object": obj, "mood": mood}
    
    if act == "give":
        obj = str(ai_response.get("object", ""))
        if world.objects.get(obj) != agent.name:
            return reject("you do not hold that")
        target = world.agents.get(str(ai_response.get("target", "")))
        if target is None or target is agent or target.zone != agent.zone:
            return reject("target is not here")
        return {"action": "give", "object": obj, "target": target.name, "mood": mood}

    if act == "wait":
        return {"action": "wait", "mood": mood}
    return reject("unknown action")

def apply(action, agent, world):
    if "mood" in action:
        agent.mood = action["mood"]
    
    act = action["action"]
    if act == "move_to":
        agent.zone = action["zone"]
    elif act == "take":
        world.objects[action["object"]] = agent.name
    elif act == "give":
        world.objects[action["object"]] = action["target"]
    
    event = {"actor": agent.name, "zone": agent.zone}
    event.update(action)
    return event

def describe(event):
    who = event["actor"]
    act = event["action"]
    if act == "say":
        if event["target"] == "all":
            to = "everyone"
        else:
            to = event["target"]
        return f'{who} said to {to}: "{event["text"]}"'
    if act == "move_to":
        return f"{who} walked to the {event['zone']}."
    if act == "take":
        return f"{who} took the {event['object']}."
    if act == "give":
        return f"{who} gave the {event['object']} to {event['target']}."
    return f"{who} waited."