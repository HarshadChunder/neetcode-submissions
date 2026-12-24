# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        balanced = True

        def is_balanced(node):
            nonlocal balanced
            
            # base case
            if node is None:
                return 0

            # subtree cases
            left_depth = is_balanced(node.left)
            right_depth = is_balanced(node.right)

            # comparison check
            if abs(left_depth - right_depth) > 1:
                balanced = False

            # returns the depth of the node
            return max(left_depth, right_depth) + 1

        # call on the root
        is_balanced(root)

        return balanced

        
        