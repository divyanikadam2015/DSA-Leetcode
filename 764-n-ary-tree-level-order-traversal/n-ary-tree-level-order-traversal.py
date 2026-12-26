"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def levelOrder(self, root: 'Node') -> List[List[int]]:

        if not root:
            return []
        result = []
        queue = [root]

        while queue:
            level = []
            n = len(queue)

            for i in range(n):
                node = queue.pop(0)
                level.append(node.val)

                for child in node.children:
                    queue.append(child)
            result.append(level)
        return result                
        