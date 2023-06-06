import random


class Rule:
    def __init__(self, options):
        self.options = options
        total_weight = sum(option.weight for option in options)
        self.weights = [option.weight / total_weight for option in options]

    def generate(self, grammar):
        option = random.choices(self.options, self.weights)[0]
        return option.generate(grammar)


class Terminal:
    def __init__(self, value):
        self.value = value

    def generate(self, _grammar):
        yield self.value

