from __future__ import annotations
from collections import defaultdict


"""
# Definition for a Node.
"""
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Solution_:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # original solution, but not good
        if node is None:
            return None

        if not node.neighbors:
            return Node(node.val)

        def collect(node):
            if node is None:
                return

            visited.add(node)
            for neighbor in node.neighbors:
                map[node.val].append(neighbor.val)
                if neighbor not in visited:
                    collect(neighbor)

        visited = set()
        map = defaultdict(list)
        collect(node)

        # основной костыль, чтобы сделать корректный алайн мапы и порядка нодов, очень легко ломается
        nodes = sorted([Node(val) for val in map], key=lambda n:n.val)
        for node in nodes:
            node.neighbors = [nodes[i - 1] for i in map[node.val]]
        return nodes[0]


class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # clean
        if node is None:
            return None

        map = {}

        def clone(node):
            if node in map:
                return map[node]

            node_copy = Node(node.val)
            map[node] = node_copy
            for nei in node.neighbors:
                # append copies of neighbors in-place
                node_copy.neighbors.append(clone(nei))

            return node_copy

        return clone(node)


s = Solution()
# n1, n2, n3 = Node(1), Node(2), Node(3)
# n1.neighbors = [n2]
# n2.neighbors = [n1, n3]
# n3.neighbors = [n2]
# g = n1
# r = s.cloneGraph(g)
# print(r)
n1, n2, n3, n4 = Node(1), Node(2), Node(3), Node(4)
n1.neighbors = [n2, n3]
n2.neighbors = [n1, n4]
n3.neighbors = [n1, n4]
n4.neighbors = [n2, n3]
g = n1
r = s.cloneGraph(g)
print(r)