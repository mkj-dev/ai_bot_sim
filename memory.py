class Memory:
    def __init__(self, max_recent=8):
        self.recent = []
        self.max_recent = max_recent

    def add(self, text):
        self.recent.append(text)
        self.recent = self.recent[-self.max_recent:]

    def as_text(self):
        if not self.recent:
            return "- (nothing yet)"
        lines = []
        for interaction in self.recent:
            lines.append(f"- {interaction}")
        return "\n".join(lines)