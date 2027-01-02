class Solution:
    def maxArea(self, heights: List[int]) -> int:
        start=0
        end=len(heights)-1
        ans=0

        while(start<end):
            val1=heights[start]
            val2=heights[end]
            ans=max(ans,min(val1,val2)*(end-start))
            if(val1>val2):
                end-=1
            else:
                start+=1
            
        return ans

