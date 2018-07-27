class Table:
    """Resolve hash collisions by separate chaining in a fixed number of buckets."""
    def __init__(self, buckets=64):
        if buckets < 1:
            raise ValueError("expected positive bucket count")
        self.buckets = [[] for _ in range(buckets)]

    def _bucket(self, key):
        return self.buckets[hash(key) % len(self.buckets)]

    def put(self, key, value):
        bucket = self._bucket(key)
        for index, (stored, _) in enumerate(bucket):
            if stored == key:
                bucket[index] = key, value
                return
        bucket.append((key, value))

    def get(self, key):
        for stored, value in self._bucket(key):
            if stored == key:
                return value
        raise KeyError(key)

    def remove(self, key):
        bucket = self._bucket(key)
        for index, item in enumerate(bucket):
            if item[0] == key:
                bucket.pop(index)
                return True
        return False
