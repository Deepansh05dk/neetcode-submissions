class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        start=n+m-1
        curr1=m-1
        curr2=n-1


        while(curr1>=0 or curr2>=0):
            if(curr1<0):
                while(curr2>=0):
                    nums1[start]=nums2[curr2]
                    start-=1
                    curr2-=1

                return nums1
            
            if(curr2<0):
                return nums1


            if(nums1[curr1]>=nums2[curr2]):
                
                nums1[start]=nums1[curr1]
                start-=1
                curr1-=1

            else:
               
                nums1[start]=nums2[curr2]
                start-=1
                curr2-=1
        return nums1

