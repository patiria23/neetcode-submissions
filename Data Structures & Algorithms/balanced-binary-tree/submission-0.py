# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def maxDepth(node):
            if not node:
                return 0
            

            left = maxDepth(node.left)
            right = maxDepth(node.right)

            # returning -1 means there is a problem.
            # this check is to see if there are problems below this node
            if left == -1 or right == -1:
                return -1
            
            # this check is to see if the current node is the problem
            if abs(left - right) > 1:
                return -1
            
            return 1 + max(left, right)
        
        return maxDepth(root) != -1
            
            

            
            


        