/**
 * Definition for a binary tree node.
 * class TreeNode {
 *     constructor(val = 0, left = null, right = null) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */

class Solution {
    /**
     * @param {TreeNode} root
     * @return {number[][]}
     */
    levelOrder(root) {
    if(root==null){
        return []
    }
    const ans=[]
    const que=[root]
    while(que.length!==0){
        
        const len=que.length
        const temp=[]
        for (let i=0;i<len;i++){
            const curr=que.shift()
            temp.push(curr.val)
            if(curr.left) que.push(curr.left)
            if(curr.right) que.push(curr.right)
        }
        ans.push(temp)
    }
    return ans
    }
}
