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
     * @param {TreeNode} p
     * @param {TreeNode} q
     * @return {boolean}
     */
    isSameTree(p, q) {
        if(p===null && q===null){
            return true
        }
        if(p===null) return false
        if(q===null) return false

        const lefttree=this.isSameTree(p.left,q.left)
        const righttree=this.isSameTree(p.right,q.right)

        if(lefttree && righttree && p.val===q.val) return true
        else return false
    }
}
