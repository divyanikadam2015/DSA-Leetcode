# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: TreeNode | None) -> int:

        def solve(node):
            if not node:
                return (0, 0)

            left = solve(node.left)
            right = solve(node.right)

            rob = node.val + left[1] + right[1]

            not_rob = max(left) + max(right)

            return (rob, not_rob)
        return max(solve(root))        
        