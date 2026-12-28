# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def traversal(self,root,ans):
        if(root==None):
            return 0

        left=self.traversal(root.left,ans)
        right=self.traversal(root.right,ans)

        if(ans[0]!=False and abs(left-right)>1):
            ans[0]=False

        return 1+max(left,right)
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        ans=[True]
        self.traversal(root,ans)
        return ans[0]

        
        