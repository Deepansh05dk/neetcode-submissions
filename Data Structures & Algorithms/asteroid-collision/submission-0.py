class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        a=[]

        for i in asteroids:
            if(i<0):
                while(len(a)>0 and a[-1]>0 and a[-1]<abs(i)):
                    a.pop()

                if(len(a)>0 and a[-1]==abs(i)):
                    a.pop()
                    continue

                if(len(a)==0 or a[-1]<0):
                    a.append(i)
            
            else:
                a.append(i)

        return a
            

