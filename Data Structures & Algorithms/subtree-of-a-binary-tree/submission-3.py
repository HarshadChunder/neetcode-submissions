# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        Subtree = False

        def isSubtree(node):
            nonlocal Subtree

            #base case
            if node is None:
                return

            #sub tree cases
            isSubtree(node.left)
            isSubtree(node.right)
            
            #condition check
            if self.isSameTree(node, subRoot):
                Subtree = True
            
            #return statement
            return

        isSubtree(root)

        return Subtree

    def isSameTree(self, root1, root2):
        equivalent = True

        def is_equivalent(node1, node2):
            nonlocal equivalent

            if node1 is None and node2 is None:
                return

            if node1 is not None and node2 is not None:
                is_equivalent(node1.left, node2.left)
                is_equivalent(node1.right, node2.right)

            if node1 is None or node2 is None:
                equivalent = False
            elif node1.val != node2.val:
                equivalent = False

            return

        is_equivalent(root1, root2)

        return equivalent
