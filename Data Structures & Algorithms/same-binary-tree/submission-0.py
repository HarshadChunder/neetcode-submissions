# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        equivalent = True

        def is_equivalent(node1, node2):
            nonlocal equivalent

            # base case
            if node1 is None and node2 is None:
                return

            # subtree cases
            if node1 is not None and node2 is not None:
                is_equivalent(node1.left, node2.left)
                is_equivalent(node1.right, node2.right)

            # comparison check
            if node1 is None or node2 is None:
                equivalent = False
            elif node1.val != node2.val:
                equivalent = False 

            # return
            return

        # call on roots of each tree
        is_equivalent(p, q)

        return equivalent
        