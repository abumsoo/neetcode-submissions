# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:
            return True
        if not root:
            return False

        if self.sameTree(root, subRoot):
            return True
        else:
            return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)


    def sameTree(self, mainRoot, subRoot):
        stack = [(mainRoot, subRoot)]

        while stack:
            mNode, sNode = stack.pop()

            if (mNode is None) != (sNode is None):
                return False

            if sNode:
                if mNode.val != sNode.val:
                    return False

                stack.append((mNode.left, sNode.left))
                stack.append((mNode.right, sNode.right))

        return True
