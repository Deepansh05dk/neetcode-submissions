class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict1={}
        for i in range(0,len(nums)):
            if(nums[i] in dict1):
                dict1[nums[i]]+=1
            else:
                dict1[nums[i]]=1
        
        max_freq = max(dict1.values())
        buckets = [[] for _ in range(max_freq + 1)]
    
    # Step 3: Fill the buckets
        for num, freq in dict1.items():
            buckets[freq].append(num)
    
    # Step 4: Collect the k most frequent elements
        result = []
        for freq in range(max_freq, 0, -1):
            for num in buckets[freq]:
                result.append(num)
                if len(result) == k:
                    return result
            