class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        temp=defaultdict(list)
        for i in range(0,len(nums)):
            curr=nums[i]

            if(curr in temp):
                if(abs(i-temp[curr][-1])<=k):
                    return True

            temp[curr].append(i)
        
        return False
        