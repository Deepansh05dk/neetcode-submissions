class Solution:
    def trap(self, height: List[int]) -> int:
        leftmax=[]
        rightmax=[]
        temp=height[0]
        for i in range(0,len(height)):
            temp=max(temp,height[i])
            leftmax.append(temp)
        temp=height[-1]
        for i in range(len(height)-1,-1,-1):
            temp=max(temp,height[i])
            rightmax.append(temp)
        ans=0
        for i in range(0,len(height)):
            ans+=min(leftmax[i],rightmax[len(height)-1-i])-height[i]

        return ans

        