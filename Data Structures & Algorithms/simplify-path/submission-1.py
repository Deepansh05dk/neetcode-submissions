class Solution:
    def simplifyPath(self, path: str) -> str:
        stack=[]

        for i in path:
            if(i=="/"):
                if(len(stack)>0 and stack[-1]=="/"):
                    continue
                elif(len(stack)>0):
                    temp=""
                    while(stack[-1]!="/"):
                        temp=stack.pop()+temp


                    if(temp=="."):
                        continue
                    elif (temp==".."):
                        stack.pop()
                        if(len(stack)>0):
                            stack.pop()
                        else:
                            stack.append('/')
                    else:
                        stack.append(temp)
                        stack.append('/')

                else:
                    stack.append("/")

            else:
                stack.append(i)

        temp=""
        while(stack[-1]!="/"):
            temp=stack.pop()+temp

            
        if (temp==".."):
            stack.pop()
            if(len(stack)>0):
                stack.pop()
        else:
            if(temp!="." and temp!=""):
                stack.append(temp)


        while(stack[-1]=="/" and len(stack)>1):
            stack.pop()
        

        ans=""
        while(len(stack)!=0):
            ans=stack.pop()+ans

        return ans


        