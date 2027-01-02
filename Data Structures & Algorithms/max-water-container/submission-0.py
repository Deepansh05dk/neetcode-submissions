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
            elif (val1<val2):
                start+=1
            else:
                if(end-start>0 and heights[start+1]>=heights[end-1]):
                    start+=1
                elif(end-start>0):
                    end-=1
            
        return ans

