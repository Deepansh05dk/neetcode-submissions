# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def postorder(self,root,ans):
        if(root==None):
            return 0

        left=self.postorder(root.left,ans)
        right=self.postorder(root.right,ans)

        temp=root.val
        if(left>0):
            temp+=left

        if(right>0):
            temp+=right

        ans[0]=max(ans[0],temp)


        if(max(left,right)>0):
            return root.val+max(left,right)
        else:
            return root.val

    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        ans=[-1001]
        self.postorder(root,ans)

        return ans[0]
        