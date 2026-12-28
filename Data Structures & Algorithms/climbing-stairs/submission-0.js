class Solution {
    /**
     * @param {number} n
     * @return {number}
     */
    climbStairs(n) {
        const arr=new Array(n+1).fill(0)
        arr[0]=1

        for(let i=0;i<n;i++){
            if(i+1<=n) arr[i+1]=arr[i+1]+arr[i]
            if(i+2<=n) arr[i+2]=arr[i+2]+arr[i]
        }

        return arr[n]
    }
}




