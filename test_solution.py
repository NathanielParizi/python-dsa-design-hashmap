import unittest

from solution import Table


class ExampleTests(unittest.TestCase):
    def test_case_1(self):
        table = Table(1)
        table.put('a', 1)
        table.put('b', 2)
        table.put('a', 3)
        self.assertEqual(table.get('a'), 3)
        table.remove('a')
        self.assertEqual(table.get('b'), 2)

    def test_case_2(self):
        with self.assertRaises(KeyError):
            Table().get('missing')


if __name__ == "__main__":
    unittest.main()
