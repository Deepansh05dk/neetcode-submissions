class Solution:
    def findMin(self, nums: List[int]) -> int:
        ans=1001

        start=0
        end=len(nums)-1

        while(start<=end):
            mid=start+int((end-start)/2)

            ans=min(ans,nums[mid])

            if(nums[mid]>nums[end]):
                start=mid+1

            else:
                end=mid-1

        return ans
        