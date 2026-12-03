# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # base: 
        if p is None and q is None:
            return True
        if p is None or q is None:
            return False
        
        if p and q and p.val == q.val:
            return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
        else:
            return False
        
        # If both are none, they're the same
        # if one is none and the other is diff, there's an issue
        # if both nodes exist, we need to check if their values are the same
        # if the left and right subtrees are the same, then we're good