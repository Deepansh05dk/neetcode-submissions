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
     * @return {number[]}
     */
    rightSideView(root) {
        const arr=new Array(100).fill(101)
        const preorder=(root,lev)=>{
        if(root===null){
            return 
        }
        arr[lev]=root.val

        preorder(root.left,lev+1)
        preorder(root.right,lev+1)


    }
    preorder(root,0)

    return arr.filter(val=>val!==101)
    }
}
