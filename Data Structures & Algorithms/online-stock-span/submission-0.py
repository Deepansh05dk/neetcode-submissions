class StockSpanner:

    def __init__(self):
        self.stack=[]

    def next(self, price: int) -> int:

        temp=1

        while(len(self.stack)>0 and self.stack[-1][0]<=price):
            temp+=self.stack.pop()[1]
        
        self.stack.append((price,temp))

        return temp
        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)