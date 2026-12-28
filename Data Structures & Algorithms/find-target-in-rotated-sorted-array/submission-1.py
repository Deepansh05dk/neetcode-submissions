class Solution:
    def search(self, nums: List[int], target: int) -> int:
        start=0
        end=len(nums)-1

        while(start<=end):
            mid=start+int((end-start)/2)

            if(nums[mid]==target):
                return mid

            if(nums[mid]>nums[-1]):
                if(nums[mid]>target):
                    if(nums[0]>target):
                        start=mid+1
                    else:
                        end=mid-1
                else:
                    start=mid+1

            else:
                if(nums[mid]<target):
                    if(nums[-1]<target):
                        end=mid-1
                    else:
                        start=mid+1
                else:
                    end=mid-1
        return -1

