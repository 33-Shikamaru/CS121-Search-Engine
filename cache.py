from collections import defaultdict

class Cache:
    def __init__(self, max_size):
        self.max_size = max_size
        self.cache = {}
        self.usage_count = defaultdict(int)

    def get(self, key):
        if key in self.cache:
            # Increment the usage count for the accessed key
            self.usage_count[key] += 1
            return self.cache[key]
        else:
            return None

    def put(self, key, value):
        if len(self.cache) >= self.max_size:
            # If the cache is full, remove the least used item
            self.evict()
        # Add the key-value pair to the cache
        self.cache[key] = value
        # Increment the usage count for the new key
        self.usage_count[key] += 1

    def evict(self):
        # Find the least used item by sorting the keys based on their usage count
        least_used_key = min(self.usage_count, key=self.usage_count.get)
        # Remove the least used item from the cache and usage count
        del self.cache[least_used_key]
        del self.usage_count[least_used_key]