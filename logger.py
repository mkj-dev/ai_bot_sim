import json
import time
from pathlib import Path

class EventLog:
    def __init__(self, folder="logs"):
        Path(folder).mkdir(exist_ok=True)
        date_timestamp = time.strftime("%Y%m%d_%H%M%S")
        self.path = Path(folder) / f"run_{date_timestamp}.jsonl"
        self.count = 0

    def write(self, kind, **data):
        entry = {"id": self.count, "time": time.strftime("%H:%M:%S"), "type": kind, **data}
        with open(self.path, "a", encoding="utf-8") as f:
            self.count += 1
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        return entry