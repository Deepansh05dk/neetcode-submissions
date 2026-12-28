class Solution:
    def rob(self, nums: List[int]) -> int:
        end=len(nums)-1
        ans=[0 for i in range(0,end+1)]
        ans[end]=nums[end]
        if(end-1>=0):
            ans[end-1]=max(nums[end],nums[end-1])

        for i in range(end-2,-1,-1):
            ans[i]=max(ans[i+1],nums[i]+ans[i+2])

        return ans[0]
        
        