import generator
def parse_grammar(grammar_file):

    rules = {}
    rule_name = None
    options = []

    with open(grammar_file, 'r') as file:
        gen = generator
        for line in file:
            line = line.strip()

            if line == '{':
                continue
            elif line == '}' and rule_name:
                rules[rule_name] = gen.Rule(options)
                rule_name = None
                options = []
            elif not line:
                continue
            elif rule_name is None:
                rule_name = line
            else:
                parts = line.split(' ')
                if parts[0].isdigit():
                    weight = int(parts[0])
                    symbols = [gen.Variable(symbol[1:-1]) if symbol.startswith('[') else gen.Terminal(symbol) for symbol in parts[1:]]
                    options.append(gen.Option(weight, symbols))
        if rule_name and options:
            rules[rule_name] = gen.Rule(options)

    return gen.Grammar(rules)

def main():
        grammar_file = input().strip()
        num_sentences = int(input().strip())
        start_variable = input().strip()

        grammar = parse_grammar(grammar_file)

        for _ in range(num_sentences):
            print(' '.join(word for word in grammar[start_variable].generate(grammar)))

if __name__ == "__main__":
    main()