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
     * @return {boolean}
     */
    isBalanced(root) {
        const postorder=(root)=>{
            if(root===null){
                return [-1,true]
            }

            const leftans=postorder(root.left)
            const rightans=postorder(root.right)

            if(leftans[1] && rightans[1] && Math.abs(leftans[0]-rightans[0])<=1){
                return [Math.max(leftans[0],rightans[0])+1,true]
            }
            else{
                return [Math.max(leftans[0],rightans[0])+1,false]
            }
        }
        return postorder(root)[1]
    }
}
