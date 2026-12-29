# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        lst = []
        def findSoln(node, depth):
            # tries to find a solution at given depth
            # searches its right node first then its left node, returns None otw
            if not node:
                return None
            if depth == len(lst):
                lst.append(node.val)
            findSoln(node.right, depth+1)
            findSoln(node.left, depth+1)

        findSoln(root,0)
        return lst