class Solution:

    def recur(self,proc,n,stack,ans):
        if(len(stack)==0):
            if(n==0):
                ans.append(proc)
                return

            else:
                stack.append("(")
                self.recur(proc+"(",n-1,stack,ans)
                stack.pop()
        else:
            if(n>0):
                stack.append("(")
                self.recur(proc+"(",n-1,stack,ans)
                stack.pop()

            stack.pop()
            self.recur(proc+")",n,stack,ans)
            stack.append("(")
                

    def generateParenthesis(self, n: int) -> List[str]:
        stack=[]
        ans=[]
        self.recur("",n,stack,ans)
        return ans
        