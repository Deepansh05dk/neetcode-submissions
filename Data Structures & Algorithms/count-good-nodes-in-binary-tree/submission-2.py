# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def traversal(self,root,curr):
        if(root==None):
            return 0

        ansl=self.traversal(root.left,max(curr,root.val))
        ansr=self.traversal(root.right,max(curr,root.val))
        ans=0
        if(root.val>=curr):
            ans+=1

        return ansl+ansr+ans

    def goodNodes(self, root: TreeNode) -> int:
        curr=-101
        return self.traversal(root,curr)


        

        