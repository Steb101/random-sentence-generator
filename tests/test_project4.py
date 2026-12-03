import unittest
from unittest.mock import patch, mock_open
import generator
from project4 import parse_grammar

class TestGenerator(unittest.TestCase):
    def setUp(self):
        self.gen = generator

        self.opt1 = self.gen.Option(1, [self.gen.Terminal("drain")])
        self.opt2 = self.gen.Option(1, [self.gen.Terminal("my wallet")])

        self.rule = self.gen.Rule([self.opt1, self.opt2])
        self.grammar = self.gen.Grammar({"Greeting": self.rule})

    def test_Terminal(self):
        terminal = self.gen.Terminal("drain")
        self.assertEqual(list(terminal.generate(None)), ["drain"])

    def test_Variable(self):
        variable = self.gen.Variable("Greeting")
        with patch('random.choices') as mocked_choices:
            mocked_choices.return_value = [self.opt1]
            self.assertEqual(list(variable.generate(self.grammar)), ["drain"])

    def test_Option(self):
        option = self.gen.Option(1, [self.gen.Terminal("drain"), self.gen.Variable("Greeting")])
        with patch('random.choices') as mocked_choices:
            mocked_choices.return_value = [self.opt1]
            self.assertEqual(list(option.generate(self.grammar)), ["drain", "drain"])

    def test_Rule(self):
        with patch('random.choices') as mocked_choices:
            mocked_choices.return_value = [self.opt1]
            self.assertEqual(list(self.rule.generate(self.grammar)), ["drain"])

    def test_Grammar(self):
        with patch('random.choices') as mocked_choices:
            mocked_choices.return_value = [self.opt1]
            self.assertEqual(list(self.grammar["Greeting"].generate(self.grammar)), ["drain"])

    def test_parse_grammar(self):
        data = """Greeting
1 "drain" "my wallet"
}"""
        m = mock_open(read_data=data)
        with patch('builtins.open', m):
            grammar = parse_grammar("dummy.txt")

        with patch('random.choices') as mocked_choices:
            mocked_choices.return_value = [self.gen.Option(1, [self.gen.Terminal("drain"), self.gen.Terminal("my wallet")])]
            self.assertEqual(list(grammar["Greeting"].generate(grammar)), ["drain", "my wallet"])

if __name__ == "__main__":
    unittest.main()