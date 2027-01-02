class Solution:
    def trap(self, height: List[int]) -> int:
        maxl=[0]*len(height)
        maxr=[0]*len(height)
        for i in range(0,len(height)-1):
            maxl[i+1]=max(maxl[i],height[i])

        for i in range(len(height)-1,0,-1):
            maxr[i-1]=max(maxr[i],height[i])

        ans=0

        for i in range(0,len(height)):
            ans+=max(0,min(maxl[i],maxr[i])-height[i])
        
        return ans
            

            
            
            