"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        d = {}
        def copy(node):
            if not node: return None
            c = Node(node.val)
            for elem in node.neighbors:
                if elem not in d:
                    d[node] = c
                    c.neighbors.append(copy(elem))
                else:
                    c.neighbors.append(d[elem])
            return c
        return copy(node)
