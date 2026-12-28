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
     * @param {TreeNode} p
     * @param {TreeNode} q
     * @return {TreeNode}
     */
    lowestCommonAncestor(root, p, q) {

        let ans=null

        const postorder=(root)=>{
            
            if(root===null) return false

            const leftans=postorder(root.left)
            const rightans=postorder(root.right)

            console.log(root.val,leftans,rightans)

            if(leftans && rightans){
                ans=root
                return true
            }

            if((leftans || rightans) && (root.val===q.val || root.val===p.val)){
                ans=root
                return true
            }

            return (root.val===p.val || root.val===q.val || leftans || rightans)
        }
        postorder(root)
        return ans
    }
}
