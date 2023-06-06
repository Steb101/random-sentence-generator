
def parse_grammar(grammar_file):
    rules = {}
    rule_name = None
    options = []

    with open(grammar_file, 'r') as file:
        for line in file:
            line = line.strip()

            if line == '{':
                continue
            elif line == '}' and rule_name:
                rules[rule_name] = rules(options)
                rule_name = None
                options = []
            elif not line:
                continue
            elif rule_name is None:
                rule_name = line

    return rules

def main():
        grammar_file = input().strip()
        num_sentences = int(input().strip())
        start_variable = input().strip()

        grammar = parse_grammar(grammar_file)

        for _ in range(num_sentences):
            print(' '.join(word for word in grammar[start_variable].generate(grammar)))

if __name__ == "__main__":
    main()