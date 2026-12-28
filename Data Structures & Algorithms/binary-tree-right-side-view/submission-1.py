# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def traversal(self,root,ans,h):
        if (root==None):
            return

        self.traversal(root.right,ans,h+1)
        if(h not in ans):
            ans[h]=root.val
        self.traversal(root.left,ans,h+1)



    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        ans={}
        self.traversal(root,ans,0)
        temp=[]
        j=0
        while(j in ans):
            temp.append(ans[j])
            j+=1
        return temp
        