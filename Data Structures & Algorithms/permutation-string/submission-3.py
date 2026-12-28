class Solution:
    def count(self,arr):
        pos=False
        neg=False

        for i in arr:
            if(i>0):
                pos=True
            if(i<0):
                neg=True

        if(neg):
            return "neg"
        if(pos):
            return "pos"
        else:
            return "zero"

    def checkInclusion(self, s1: str, s2: str) -> bool:
        arr=[0 for i in range(0,27)]
        for i in s1:
            curr=ord(i)-97
            arr[curr]+=1


        start=0
        end=0

        while(end<len(s2)):
            curr=ord(s2[end])-97
            arr[curr]-=1

            cont=self.count(arr)

            if(cont=="zero"):
                return True

            while(cont=="neg"):
                curr1=ord(s2[start])-97
                arr[curr1]+=1
                start+=1
                cont=self.count(arr)

            end+=1

        return False



        