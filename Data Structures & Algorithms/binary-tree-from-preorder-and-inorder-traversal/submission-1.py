# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_index = {}
        preorder_idx = 0
        for idx, val in enumerate(inorder):
            inorder_index[val] = idx

        def build_tree(preorder_idx, start, end):
            #base case
            if start > end:
                return
            
            #process the node
            value = preorder[preorder_idx]
            node = TreeNode(value)

            left_size = inorder_index[value] - start
            right_size = end - inorder_index[value]
            
            #subtree cases
            if left_size > 0:
                node.left = build_tree(preorder_idx + 1, start, inorder_index[value] - 1)
            else:
                node.left = None
            if right_size > 0:
                node.right = build_tree(preorder_idx + left_size + 1, inorder_index[value] + 1, end)
            else:
                node.right = None

            #return
            return node

        tree = build_tree(preorder_idx, 0, len(inorder) - 1)

        return tree
