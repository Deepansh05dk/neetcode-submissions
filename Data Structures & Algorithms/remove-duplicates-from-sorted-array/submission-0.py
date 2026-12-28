class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        i=0
        temp={}

        while(i<len(nums)):
            if(nums[i] not in temp):
                temp[nums[i]]=True
            
            i+=1
            
        uniq=list(temp.keys())

        for i in range(0,len(uniq)):
            nums[i]=uniq[i]

        return len(uniq)