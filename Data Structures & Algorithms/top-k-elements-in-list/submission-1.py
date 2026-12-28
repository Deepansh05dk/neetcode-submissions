class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict1={}
        for i in range(0,len(nums)):
            if(nums[i] in dict1):
                dict1[nums[i]]+=1
            else:
                dict1[nums[i]]=1
        
        keys=sorted(dict1.keys(), key=lambda x: dict1[x], reverse=True)
        return keys[0:k]
        