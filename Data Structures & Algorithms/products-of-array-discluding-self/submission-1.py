class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        leftprod=[1]
        rightprod=[1]


        for i in range(0,len(nums)-1):
            leftprod.append(leftprod[-1]*nums[i])

        for i in range(len(nums)-1,0,-1):
            rightprod.insert(0,rightprod[0]*nums[i])

        return [leftprod[i]*rightprod[i] for i in range(0,len(nums))]

        