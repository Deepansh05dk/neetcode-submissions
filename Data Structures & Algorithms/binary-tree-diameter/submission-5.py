# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode],ans) -> int:
        if(root==None):
            return 0

        lheight=self.maxDepth(root.left,ans)
        rheight=self.maxDepth(root.right,ans)

        ans[0]=max(ans[0],lheight+rheight)
        return 1 + max(lheight,rheight)
        

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        ans=[0]
        self.maxDepth(root,ans)
        return ans[0]

        
        