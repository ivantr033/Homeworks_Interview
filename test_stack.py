import unittest

from stack import Stack

class TestStack(unittest.TestCase):
    def test_parenthesis_params(self):
        stack = Stack()
        params = [
            ['(((([{}]))))', 'Сбалансированно'],
            ['[([])((([[[]]])))]{()}', 'Сбалансированно'],
            ['{{[()]}}', 'Сбалансированно'],
            ['}{}', 'Несбалансированно'],
            ['{{[(])]}}', 'Несбалансированно'],
            ['[[{())}]', 'Несбалансированно']
        ]
        for i, (string, expected) in enumerate(params):
            with self.subTest(i):
                stack.push(string)
                result = stack.balanced()
                self.assertEqual(expected, result)
                stack.clear()

    def test_stack(self):
        stack = Stack()
        self.assertEqual(stack.is_empty(), True)
        stack.push('[[{())}]')
        self.assertEqual(stack.pop(), ']')
        self.assertEqual(stack.peek(), '}')
        self.assertEqual(stack.size(), 7)