# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        que=[(root,0)]
        ans=[]

        if(root==None):
            return ans

        while(len(que)!=0):
            curr=que.pop(0)

            if(curr[1]>len(ans)-1):
                ans.append([])

            ans[curr[1]].append(curr[0].val)

            if(curr[0].left):
                que.append((curr[0].left,curr[1]+1))
            if(curr[0].right):
                que.append((curr[0].right,curr[1]+1))


        return ans
        