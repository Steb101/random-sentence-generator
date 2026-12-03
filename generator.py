import random

class Terminal:
    def __init__(self, value):
        self.value = value

    def generate(self, _grammar):
        yield self.value

class Variable:
    def __init__(self, name):
        self.name = name

    def generate(self, grammar):
        for fragment in grammar[self.name].generate(grammar):
            yield fragment

class Option:
    def __init__(self, weight, symbols):
        self.weight = weight
        self.symbols = symbols

    def generate(self, grammar):
        for symbol in self.symbols:
            for fragment in symbol.generate(grammar):
                yield fragment

class Rule:
    def __init__(self, options):
        self.options = options
        total_weight = sum(option.weight for option in options)
        self.weights = [option.weight / total_weight for option in options]

    def generate(self, grammar):
        option = random.choices(self.options, self.weights)[0]
        return option.generate(grammar)

class Grammar:
    def __init__(self, rules):
        self.rules = rules

    def __getitem__(self, name):
        return self.rules[name]