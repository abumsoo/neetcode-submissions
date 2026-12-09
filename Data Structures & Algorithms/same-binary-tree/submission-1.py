# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        p_stack = [p]
        q_stack = [q]

        while p_stack and q_stack:
            p_node = p_stack.pop()
            q_node = q_stack.pop()

            if p_node and q_node:
                if p_node.val != q_node.val:
                    return False
                if p_node:
                    p_stack.append(p_node.left)
                    p_stack.append(p_node.right)
                if q_node:
                    q_stack.append(q_node.left)
                    q_stack.append(q_node.right)
            else:
                if (q_node is None) != (p_node is None):
                    return False

        return True
            
