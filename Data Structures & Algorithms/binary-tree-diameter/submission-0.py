# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter = 0

        def get_depth(node):
            nonlocal diameter

            if not node:
                return 0

            depth_left = get_depth(node.left)
            depth_right = get_depth(node.right)
            
            diameter = max(diameter, depth_left + depth_right)

            return max(depth_left, depth_right) + 1

        get_depth(root)

        return diameter