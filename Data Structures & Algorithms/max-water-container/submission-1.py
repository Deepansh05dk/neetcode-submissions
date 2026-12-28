class Solution:
    def maxArea(self, heights: List[int]) -> int:
        ans=-1

        start=0
        end=len(heights)-1

        while(start<end):
            f=heights[start]
            s=heights[end]
            ans=max(ans,min(f,s)*(end-start))

            if(f<=s):
                start+=1

            else:
                end-=1

        return ans
        