# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        good_nodes = 0

        def determine_good_nodes(node, max_value):
            nonlocal good_nodes

            #base case
            if node is None:
                return

            #process the node
            if node.val >= max_value:
                max_value = node.val
                good_nodes += 1

            #subtree cases
            determine_good_nodes(node.left, max_value)
            determine_good_nodes(node.right, max_value)

            #return
            return

        determine_good_nodes(root, root.val)

        return good_nodes
        