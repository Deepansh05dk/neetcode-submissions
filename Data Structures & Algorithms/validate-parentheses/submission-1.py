class Solution:
    def isValid(self, s: str) -> bool:
        dict1={'}':'{',')':'(',']':'['}
        stack=[]

        for i in s:
            if(i=='{' or i=='(' or i=='['):
                stack.append(i)
            
            else:
                if(len(stack)>0 and stack[-1]==dict1[i]):
                    stack.pop()
                else:
                    return False
            
        return len(stack)==0


        