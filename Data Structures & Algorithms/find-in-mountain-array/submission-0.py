class Solution:
    def findpeak(self, mountainArr):
        start=0
        end=mountainArr.length()-1

        while(start<=end):
            mid=start+int((end-start)/2)

            if(mountainArr.get(mid)>mountainArr.get(mid+1) and mountainArr.get(mid)>mountainArr.get(mid-1)):
                return mid

            if(mountainArr.get(mid)>mountainArr.get(mid+1) and mountainArr.get(mid)<mountainArr.get(mid-1)):
                end=mid-1

            else:
                start=mid+1

        return -1

    def binarysearch(self,mountainArr,start,end,target,rev=False):
        while(start<=end):
            mid=start+int((end-start)/2)

            if(target==mountainArr.get(mid)):
                return mid

            if(target>mountainArr.get(mid)):
                if(rev==False):
                    start=mid+1
                else:
                    end=mid-1

            else:
                if(rev==True):
                    start=mid+1
                else:
                    end=mid-1

        return -1

    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        peak=self.findpeak(mountainArr)
        if(peak==-1):
            return -1

        if(mountainArr.get(peak)==target):
            return peak

        left=self.binarysearch(mountainArr,0,peak-1,target)
        right=self.binarysearch(mountainArr,peak+1,mountainArr.length()-1,target,True)
        

        if(left!=-1):
            return left

        if(right!=-1):
            return right

        return -1