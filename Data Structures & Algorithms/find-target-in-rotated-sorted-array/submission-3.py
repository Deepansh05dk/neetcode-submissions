class Solution:
    def search(self, nums: List[int], target: int) -> int:
        start=0
        end=len(nums)-1
        while(start<=end):
            mid=start+int((end-start)/2)

            if(target==nums[mid]):
                return mid

            if(target>nums[mid]):
                if(nums[mid]<nums[start] and target>nums[end]):
                    end=mid-1
                else:
                    start=mid+1

            else:
                if(nums[mid]>nums[end] and target<nums[start]):
                    start=mid+1

                else:
                    end=mid-1

        return -1


        


        