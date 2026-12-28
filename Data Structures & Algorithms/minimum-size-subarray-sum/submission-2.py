class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        start=0
        end=-1
        currsum=0
        ans=len(nums)+1

        while(end<len(nums)):
            while(start<=end and currsum>=target):
                ans=min(ans,end-start+1)
                currsum-=nums[start]
                start+=1
            
            end+=1
            if(end<len(nums)):
                currsum+=nums[end]

        
        return ans if(ans<=len(nums)) else 0
                