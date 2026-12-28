# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode],a) -> int:
        if(root==None):
            return 0
        a[root]=1+max(self.maxDepth(root.left,a),self.maxDepth(root.right,a))
        return a[root]

    def postorder(self,root,a,ans):
        if(root==None):
            return

        self.postorder(root.left,a,ans)
        self.postorder(root.right,a,ans)
        hleft=a[root.left] if root.left!=None else 0
        hright=a[root.right] if root.right!=None else 0
        ans[0]=max(ans[0],hleft+hright+1)


    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        a={}
        self.maxDepth(root,a)
        ans=[1]
        self.postorder(root,a,ans)
        return ans[0]-1

        
        