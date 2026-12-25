# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        lca = None

        def determine_lca(node, target1, target2):
            nonlocal lca

            if node is None:
                return

            if target1.val > node.val and target2.val > node.val:
                determine_lca(node.right, target1, target2)
            elif target1.val < node.val and target2.val < node.val:
                determine_lca(node.left, target1, target2)
            else:
                lca = node

            return

        determine_lca(root, p, q)

        return lca

    def checkSubtree(self, root, target):
        present = False

        def isNodePresent(node, target):
            nonlocal present

            #base case
            if node is None:
                return

            #sub tree
            if target.val > node.val:
                isNodePresent(node.right, target)
            else:
                isNodePresent(node.left, target)
            
            #condition checks
            if node.val == target.val:
                present = True

            #return
            return

        isNodePresent(root, target)

        return present
