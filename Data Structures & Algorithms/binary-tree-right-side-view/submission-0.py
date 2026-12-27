# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import defaultdict

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        groups = defaultdict(list)

        def traverse_level(node, depth):
            if node is None:
                return

            #process the node
            groups[depth].append(node.val)

            #subtree cases
            traverse_level(node.left, depth + 1)
            traverse_level(node.right, depth + 1)

            return

        traverse_level(root, 0)

        right_side_values = []
        for key, value in groups.items():
            right_side_values.append(value[-1])

        return right_side_values