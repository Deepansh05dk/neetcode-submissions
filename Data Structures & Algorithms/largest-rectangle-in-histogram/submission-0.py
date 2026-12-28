class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n=len(heights)
        leftsmall=[-1 for i in range(0,n)]
        rightsmall=[n for i in range(0,n)]

        stack=[]

        for i in range(n-1,-1,-1):

            while(len(stack)>0 and stack[-1][0]>=heights[i]):
                stack.pop()

            if(len(stack)>0):
                rightsmall[i]=stack[-1][1]

            stack.append((heights[i],i))

        stack=[]

        for i in range(0,n):

            while(len(stack)>0 and stack[-1][0]>=heights[i]):
                stack.pop()

            if(len(stack)>0):
                leftsmall[i]=stack[-1][1]

            stack.append((heights[i],i))

        ans=0

        for i in range(0,n):
            ans=max((i-leftsmall[i]-1+1+rightsmall[i]-i-1)*heights[i],ans)

        return ans
