# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import math

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        valid = True
        min_value = -math.inf
        max_value = math.inf

        def traverse_level(node, lower, upper):
            nonlocal valid

            #base case
            if node is None:
                return

            #process node
            #every node on the left must be less than, every node on the right must be greater than
            #as we traverse, every node on the left should still be greater than parents parent, so we only update max value when traveling right
            if node.val <= lower or node.val >= upper:
                valid = False

            #sub tree cases
            traverse_level(node.left, lower, node.val)
            traverse_level(node.right, node.val, upper)
            
            #return
            return

        traverse_level(root, min_value, max_value)

        return valid