class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        s=-1
        e=len(nums)

        temp=0

        while(temp<e):
            if(nums[temp]==0):
                s+=1
                nums[s],nums[temp]=nums[temp],nums[s]
                if(temp==s):
                    temp+=1

            elif (nums[temp]==2):
                e-=1
                nums[e],nums[temp]=nums[temp],nums[e]

            else:
                temp+=1

        


        


        