class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack=[]
        temp=temperatures
        n=len(temperatures)
        result=[0 for i in range(0,n)]
        

        for i in range(n-1,-1,-1):

            if(len(stack)==0):
                stack.append((temp[i],i))
               
            else:
                while(len(stack)!=0 and stack[-1][0]<=temp[i]):
                    stack.pop()

                if(len(stack)!=0):
                   result[i]=stack[-1][1]-i

                stack.append((temp[i],i))
            

        return result

                
                

            

        


    




