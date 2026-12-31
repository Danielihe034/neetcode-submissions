# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root):
        total = 0

        def dfs(node):
            nonlocal total

            if not node:                    # 1
                return 0

            left = dfs(node.left)           # 2
            right = dfs(node.right)         # 3

            total = max(total, left + right) # 4

            return 1 + max(left, right)     # 5
        dfs(root)
        return total
            
            

        
