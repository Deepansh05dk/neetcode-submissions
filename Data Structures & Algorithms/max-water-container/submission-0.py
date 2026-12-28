class Solution:
    def maxArea(self, heights: List[int]) -> int:
        start=0
        end=len(heights)-1
        res=0
        length=len(heights)-1
        while(start<end):
            res=max(res,length*min(heights[start],heights[end]))
            if(heights[start]>heights[end]):
                end-=1
            else:
                start+=1
            length-=1
        return res
            


