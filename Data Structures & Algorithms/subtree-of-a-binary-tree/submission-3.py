# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if(p==None and q==None):
            return True

        if(p==None or q==None):
            return False

        left=self.isSameTree(p.left,q.left)
        right=self.isSameTree(p.right,q.right)

        if(left and right and p.val==q.val):
            return True
        else:
            return False

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if(root==None):
            return False

        if(root.val==subRoot.val):
            temp=self.isSameTree(root,subRoot)
            if(temp==True):
                return temp

        left=self.isSubtree(root.left,subRoot)
        right=self.isSubtree(root.right,subRoot)

        return left or right
        