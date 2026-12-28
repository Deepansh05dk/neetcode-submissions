class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        ans=0

        r=len(people)-1
        l=0

        while(l<=r):
            if(people[r]+people[l]<=limit):
                ans+=1
                l+=1
                r-=1

            else:
                ans+=1
                r-=1

        return ans
