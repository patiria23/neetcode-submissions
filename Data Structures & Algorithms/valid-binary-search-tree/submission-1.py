# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def dfs(node, low, hi):
            if not node:
                return True
            
            if not (low < node.val < hi):
                return False
            
            left_ok = dfs(node.left, low, node.val)
            right_ok = dfs(node.right, node.val, hi)

            return left_ok and right_ok
        
        return dfs(root, float("-inf"), float("inf"))


        