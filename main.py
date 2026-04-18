class Cache:
    def __init__(self):
        self.cache = {}

    def get(self, key):
        return self.cache.get(key)

    def set(self, key, value):
        self.cache[key] = value

    def delete(self, key):
        if key in self.cache:
            del self.cache[key]

    def size(self):
        return len(self.cache)

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
        self.order = []

    def get(self, key):
        if key in self.cache:
            self.order.remove(key)
            self.order.append(key)
            return self.cache[key]
        return None

    def set(self, key, value):
        if key in self.cache:
            self.cache[key] = value
            self.order.remove(key)
            self.order.append(key)
        elif len(self.cache) < self.capacity:
            self.cache[key] = value
            self.order.append(key)
        else:
            oldest_key = self.order.pop(0)
            del self.cache[oldest_key]
            self.cache[key] = value
            self.order.append(key)

    def delete(self, key):
        if key in self.cache:
            del self.cache[key]
            self.order.remove(key)

    def size(self):
        return len(self.cache)

cache = Cache()
lru_cache = LRUCache(5)

cache.set('key1', 'value1')
cache.set('key2', 'value2')
print(cache.get('key1'))
print(cache.size())

lru_cache.set('key1', 'value1')
lru_cache.set('key2', 'value2')
print(lru_cache.get('key1'))
print(lru_cache.size())