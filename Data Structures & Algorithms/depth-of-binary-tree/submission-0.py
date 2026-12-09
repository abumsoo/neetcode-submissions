# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        return self.dfs(root, 0)
    
    def dfs(self, root: Optional[TreeNode], count: int) -> int:
        if not root:
            return count
        
        return max(
            self.dfs(root.left, count + 1),
            self.dfs(root.right, count + 1))