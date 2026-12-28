# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        self.prev = None
        
        # A flag to track if the tree is valid
        self.is_valid = True

        def inorder_traversal(node):
            if node is None:
                return

            # Traverse the left subtree
            inorder_traversal(node.left)

            # Check the current node
            # If the current node's value is less than or equal to the previous node's value, it's not a valid BST.
            if self.prev is not None and node.val <= self.prev:
                self.is_valid = False
                return

            # Update the previous value to the current node's value
            self.prev = node.val

            # Traverse the right subtree
            inorder_traversal(node.right)

        inorder_traversal(root)
        return self.is_valid

        

        

        
        