# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        counter = 0
        result = None

        def traverse_level(node):
            nonlocal counter
            nonlocal result

            #base case
            if node is None:
                return

            #sub tree cases
            traverse_level(node.left)

            #process the node
            counter += 1
            if counter == k:
                result = node.val

            traverse_level(node.right)

            #return
            return

        traverse_level(root)

        return result

