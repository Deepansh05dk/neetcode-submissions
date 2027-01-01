class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefixprod =[1 for i in range(0,len(nums)) ]
        suffixprod=[1 for i in range(0,len(nums))]

        for i in range(1,len(nums)):
            prefixprod[i]= prefixprod[i-1]*nums[i-1]

        for i in range(len(nums)-2,-1,-1):
            suffixprod[i]=  suffixprod[i+1]*nums[i+1]

        return [prefixprod[i]*suffixprod[i] for i in range(0,len(nums))]

