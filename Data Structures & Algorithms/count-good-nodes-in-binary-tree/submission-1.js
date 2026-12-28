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
     * @return {number}
     */
    goodNodes(root) {
        const ans=[]

        const preorder=(root,max)=>{
            if(root===null) return 

            if(root.val>=max) {
                ans.push(root.val)
                max=root.val
            }
            
            preorder(root.left,max)
            preorder(root.right,max)
            
        }

        preorder(root,-101)

        return ans.length
    }
}
