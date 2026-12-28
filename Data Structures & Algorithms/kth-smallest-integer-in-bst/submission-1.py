# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def inorder(self,root,ans):
        if (not root):
            return

        self.inorder(root.left,ans)
        if(ans[0]==1):
            ans[1]=root.val
        ans[0]-=1
        self.inorder(root.right,ans)

    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        ans=[k,-1]
        self.inorder(root,ans)
        return ans[1]

        