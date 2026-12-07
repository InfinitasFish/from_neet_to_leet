from __future__ import annotations
from collections import OrderedDict


class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None


class LRUCache_:
    # using orderedDict and .move_to_end()
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("Error: invalid LRU capacity")
        self.capacity = capacity
        self.map = OrderedDict()

    def get(self, key: int) -> int:
        if key in self.map:
            # move element to the end
            self.map.move_to_end(key, last=True)
            return self.map[key]
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            self.map.move_to_end(key, last=True)

        self.map[key] = value
        # remove the least recently used key (first one)
        if len(self.map) > self.capacity:
            self.map.pop(next(iter(self.map.keys())))


class LRUCache:
    # using double linked list
    def __init__(self, capacity: int):
        self.capacity = capacity
        # map points to nodes
        self.map = {}

        # left - LRU, right - most RU
        # we need two dummy nodes to not break anything
        self.left = Node(0, 0)
        self.right = Node(0, 0)

        # double link
        self.left.next = self.right
        self.right.prev = self.left

    # remove from linked list by reassigning next and prev pointers of neighbor nodes
    def _remove(self, node):
        prev = node.prev
        next = node.next
        prev.next = next
        next.prev = prev

    # insert node at right
    def _insert(self, node):
        prev = self.right.prev
        next = self.right

        prev.next = node
        node.next = self.right
        node.prev = prev
        next.prev = node

    def get(self, key: int) -> int:
        if key in self.map:
            # update to MRU
            self._remove(self.map[key])
            self._insert(self.map[key])
            return self.map[key].val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            self._remove(self.map[key])

        self.map[key] = Node(key, value)
        self._insert(self.map[key])

        if len(self.map) > self.capacity:
            # remove the lru from list and delete it from map
            lru = self.left.next
            self._remove(lru)
            del self.map[lru.key]


s = LRUCache(1)
s.put(1, 1)
s.put(2, 2)
print(s.get(1))
s.put(3, 3)
print(s.get(2))
s.put(4, 4)
print(s.get(1))
print(s.get(3))
print(s.get(4))

