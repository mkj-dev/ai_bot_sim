import json
from ollama import chat

class LLM:
    def __init__(self, model="llama3.1:8b", options=None):
        self.model = model
        if options is None:
            options = {"num_ctx": 8192, "temperature": 0.8}
        self.options = options

    def ask_llm(self, system, user):
        try:
            response = chat(
                model = self.model,
                messages = [
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
                format="json",
                options = self.options
            )
            text = response.message.content
            if not text:
                text = "{}"
            return json.loads(text)
        except Exception as ex:
            return {"error": str(ex)}

class FakeLLM:
    def __init__(self):
        self.calls = 0

    def ask_llm(self, system, user):
        self.calls += 1
        return {
            "action": "say",
            "target": "all",
            "text": f"Test line {self.calls}",
            "mood": "calm",
        }