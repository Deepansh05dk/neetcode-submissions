class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m=len(matrix)
        n=len(matrix[0])
        ans=0

    # finding coloumn

        startc=0
        endc=m-1

        while(startc<=endc):
            mid=startc +int((endc-startc)/2)

            if(matrix[mid][0]<=target<=matrix[mid][n-1]):
                ans=mid
                break
            elif (matrix[mid][0]>target):
                endc=mid-1
            else:
                startc=mid+1

        
        start=0
        end=n-1

        while(start<=end):
            mid=start +int((end-start)/2)

            if(matrix[ans][mid]==target):
                return True

            elif (matrix[ans][mid]>target):
                end=mid-1
            else:
                start=mid+1

        return False

        