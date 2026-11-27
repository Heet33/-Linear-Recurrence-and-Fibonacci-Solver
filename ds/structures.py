"""Small DSA utilities used by the project."""
class Stack:
    def __init__(self): self._items=[]
    def push(self, item): self._items.append(item)
    def pop(self):
        if not self._items: raise IndexError("pop from empty stack")
        return self._items.pop()
    def is_empty(self): return not self._items

class LRUCache:
    """Tiny LRU cache for repeated term requests."""
    def __init__(self, capacity=128):
        if capacity < 1: raise ValueError("capacity must be positive")
        self.capacity=capacity
        self.data={}
        self.order=[]
    def get(self, key):
        if key not in self.data: return None
        self.order.remove(key); self.order.append(key)
        return self.data[key]
    def put(self, key, value):
        if key in self.data: self.order.remove(key)
        elif len(self.data)>=self.capacity:
            oldest=self.order.pop(0); del self.data[oldest]
        self.data[key]=value; self.order.append(key)
