class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        temp={}

        for i in range(0,len(position)):
            pos=position[i]
            sp=speed[i]
            temp[pos]=(target-pos)/sp

        position.sort()
        stack=[]

        for i in range(len(position)-1,-1,-1):
            if(len(stack)==0):
                stack.append(position[i])
                continue

            if(len(stack)!=0  and temp[stack[-1]]<temp[position[i]]):
                stack.append(position[i])

        return len(stack)
                


        