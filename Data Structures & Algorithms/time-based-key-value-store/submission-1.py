class TimeMap:

    def __init__(self):
        self.store={}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if(key in self.store):
            self.store[key].append((value,timestamp))

        else:
            self.store[key]=[(value,timestamp)]
        

    def get(self, key: str, timestamp: int) -> str:

        if(key not in self.store):
            return ""

        values=self.store[key]
        print(values)
        start=0
        end=len(values)-1
        ans=-1

        while(start<=end):
            mid=start+int((end-start)/2)

            if(values[mid][1]==timestamp):
                ans=mid
                break

            if(values[mid][1]>timestamp):
                end=mid-1

            else:
                start=mid+1

        print(end)
        if(ans==-1):
            ans=end

        if(ans==-1):
            return ""
        else:
            return values[ans][0]

        
