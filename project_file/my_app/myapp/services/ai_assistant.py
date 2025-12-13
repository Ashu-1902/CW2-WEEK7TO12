class AIAssistant:
    def __init__(self, model="gpt"):
        self.model = model

    def generate_response(self, prompt):
        return f"AI Response ({self.model}): {prompt}"
