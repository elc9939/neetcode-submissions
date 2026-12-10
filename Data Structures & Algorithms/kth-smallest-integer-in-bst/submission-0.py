# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        d = {}
        def count(root):
            if root in d: return d[root]
            if not root: return 0
            d[root] = count(root.left) + count(root.right) + 1
            return d[root]
        
        count(root)

        def helper(root, k):
            c = count(root.left)
            if c == k-1: return root.val
            if c < k-1: return helper(root.right, k-c-1)
            return helper(root.left, k)

        return helper(root,k)