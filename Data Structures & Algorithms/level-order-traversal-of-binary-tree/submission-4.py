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
            #base case
            if node is None:
                return

            #condition check
            groups[depth].append(node.val)

            #subtree cases
            traverse_level(node.left, depth + 1)
            traverse_level(node.right, depth + 1) 

            #return
            return
        
        traverse_level(root, 0)

        output = []

        for key, value in groups.items():
            output.append(value)

        return output