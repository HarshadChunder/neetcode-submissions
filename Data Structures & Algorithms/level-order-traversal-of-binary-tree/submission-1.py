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
            traverse_level(node.left, depth + 1)
            traverse_level(node.right, depth + 1) 

            #condition check

            groups[depth].append(node.val)

            #return
            return
        
        traverse_level(root, 0)

        output = []

        for key, value in sorted(groups.items()):
            output.append(value)

        return output