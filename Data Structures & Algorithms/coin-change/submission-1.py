class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        arr=[None for i in range(0,amount+1)]
        arr[0]=0
        temp=0

        while(temp<=amount):
            if(arr[temp]==None):
                temp+=1
                continue

            for i in coins:
                if(temp+i<=amount):
                    if(arr[temp+i]==None):
                        arr[temp+i]=arr[temp]+1
                    else:
                        arr[temp+i]=min(arr[temp]+1,arr[temp+i])
            temp+=1

        return arr[amount] if(arr[amount]!=None) else -1


        

        