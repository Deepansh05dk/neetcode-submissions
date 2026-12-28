class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        leftproduct=[ 1 for _ in range(0,len(nums))]
        rightproduct=[ 1 for _ in range(0,len(nums))]

        for i in range(0,len(nums)-1):
            leftproduct[i+1]=leftproduct[i]*nums[i]
        for i in range(len(nums)-1,0,-1):
            rightproduct[i-1]=rightproduct[i]*nums[i]
        
        return [leftproduct[i]*rightproduct[i] for i in range(0,len(nums))]


        