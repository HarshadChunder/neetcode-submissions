# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import defaultdict

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        groups = defaultdict(list)

        def traverse_level(node, depth):
            nonlocal groups

            #base case
            if node is None:
                return None, 0

            #subtree cases
            val_left, depth_left = traverse_level(node.left, depth + 1)
            val_right, depth_right = traverse_level(node.right, depth + 1) 
            #condition check

            if val_left is not None:
                groups[depth_left].append(val_left)

            if val_right is not None:
                groups[depth_right].append(val_right)

            #return
            return node.val, depth
        if root:    
            groups[0].append(root.val)
        
        traverse_level(root, 0)

        output = []

        for key, value in sorted(groups.items()):
            output.append(value)

        return output