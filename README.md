# Design HashMap in Python

Resolve hash collisions by separate chaining in a fixed number of buckets.

## Worked test case

```python
import unittest
from solution import Table

class Example(unittest.TestCase):
    def test_example(self):
        table = Table(1)
        table.put('a', 1)
        table.put('b', 2)
        table.put('a', 3)
        self.assertEqual(table.get('a'), 3)
        table.remove('a')
        self.assertEqual(table.get('b'), 2)
```

## Big O complexity

For constant-cost keys, expected O(1 + n/b) time per operation under uniform hashing, worst O(n). O(n + b) space for n entries and b buckets.

## Run the tests

```sh
python3 -m unittest -v
```
