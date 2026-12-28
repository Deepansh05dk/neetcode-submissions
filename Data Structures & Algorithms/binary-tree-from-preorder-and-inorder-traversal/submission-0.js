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

// root , left , right
// left root right
class Solution {
    /**
     * @param {number[]} preorder
     * @param {number[]} inorder
     * @return {TreeNode}
     */
    buildTree(preorder, inorder) {
        let index=0

        const trav=(inorder)=>{
            if(inorder.length===0) return null

            if(inorder.length===1){
                index+=1
                return new TreeNode(inorder[0])
            }

            console.log(inorder)
            const rootindex=inorder.findIndex((val)=>val===preorder[index])
            console.log(rootindex)

            const leftinorder=inorder.slice(0,-(inorder.length-rootindex)) || []
            const rightinorder=inorder.slice(rootindex+1) || []

            const root= new TreeNode(preorder[index])
            index+=1
            root.left=trav(leftinorder)
            root.right=trav(rightinorder)

            return root
            
        }
    return trav(inorder)
}   
}
