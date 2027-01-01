class Solution:
    def twoSum(self, numbers: List[int],start,end,target: int) -> List[List[int]]:
        ans=[]
        while(start<end):
            if(numbers[start]+numbers[end]==target):
                ans.append([numbers[start],numbers[end]])
                start+=1
                end-=1
                while(start<end and numbers[start]==numbers[start-1]):
                    start+=1
                while(start<end and end<len(numbers)-1 and numbers[end]==numbers[end+1]):
                    end-=1

            elif (numbers[start]+numbers[end]>target):
                end-=1
            else:
                start+=1
        
        return ans
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        temp=0
        ans=[]

        print(nums)
        for i in range(0,len(nums)):
            val=nums[i]
            if(i>0 and nums[i-1]==nums[i]):
                continue
            
            if(val>0):
                return ans
            twosum=self.twoSum(nums,i+1,len(nums)-1,-val)
            print(twosum)
            if(len( twosum)):
                ans.extend([i+[val] for i in twosum])
        
        return ans
            

            
