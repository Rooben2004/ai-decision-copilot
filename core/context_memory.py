class ContextMemory:
    def __init__(self):
        self.answers = {}

    def store(self, question, answer):
        self.answers[question] = answer

    def summary(self):
        return self.answers
