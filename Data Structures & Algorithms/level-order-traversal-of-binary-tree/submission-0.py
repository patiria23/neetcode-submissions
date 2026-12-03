# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        q = collections.deque()
        q.append(root)
        # create a queue

        while q:
            # get num times loop should run (number of nodes in each layer)
            qLen = len(q)
            level = []

            for i in range(qLen):
                # current node. will explore right and left
                node = q.popleft()
                if node:
                    # if node is not null, add value to level. adding current level nodes.
                    level.append(node.val)
                    # adding to queue for next level of traversal
                    q.append(node.left)
                    q.append(node.right)

            if level:
                res.append(level)
            
        return res


        