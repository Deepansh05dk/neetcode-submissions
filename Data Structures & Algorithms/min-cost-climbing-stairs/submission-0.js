class Solution {
    /**
     * @param {number[]} cost
     * @return {number}
     */
    minCostClimbingStairs(cost) {
        const result=Array(cost.length+1).fill(Infinity)
        result[0]=0
        result[1]=0
        const len=cost.length+1

        for (let index in cost){
            index=Number(index)
            if(index+1<len){
                result[index+1]=Math.min(result[index+1],cost[index]+result[index])
            }
            if(index+2<len){
                result[index+2]=Math.min(result[index+2],cost[index]+result[index])
            }
        }
        return result[result.length-1]
    }
}
