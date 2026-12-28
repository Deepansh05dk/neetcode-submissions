
class LRUCache:

    def __init__(self, capacity: int):
        self.ordict={}
        self.cap=capacity
        

    def get(self, key: int) -> int:
        if(key in self.ordict):
            value=self.ordict[key]
            del self.ordict[key]
            self.ordict[key]=value
            return value

        else:
            return -1

    def put(self, key: int, value: int) -> None:

        if(key in self.ordict):
            del self.ordict[key]

        self.ordict[key]=value

        if(self.cap<len(self.ordict)):
            first=list(self.ordict.keys())[0]
            del self.ordict[first]

       

    

        
        
