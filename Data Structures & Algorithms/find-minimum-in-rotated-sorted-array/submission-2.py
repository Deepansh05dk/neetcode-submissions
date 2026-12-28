class Solution:
    def findMin(self, nums: List[int]) -> int:

        start=0
        end=len(nums)-1

        while(start<=end):
            mid=start+int((end-start)/2)

            if(mid==0 and nums[0]<=nums[-1]):
                return nums[mid]

            if(nums[mid-1]>nums[mid]):
                return nums[mid]

            if(nums[mid]>nums[-1]):
                start=mid+1

            else:
                end=mid-1

        







