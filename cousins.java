// Time Complexity : O(n), where n is the number of nodes in the tree
// Space Complexity : O(n), for the queue
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No problems faced


// Your code here along with comments explaining your approach
// Two nodes are cousins if they are on the same level but have different parents.
// I use a queue to go through the tree level by level.
// For each level, I reset check1, check2 and the two parent pointers.
// Instead of checking the current node, I check its children, so I already know the parent when I find x or y.
// When I find x, I save its parent in pos1, and when I find y, I save its parent in pos2.
// I also add the children to the queue for the next level.
// If both show up on the same level with different parents, I return true.
// If that never happens, I return false.
/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */
class Solution {
    // boolean check;
    // int l1,l2;
    // TreeNode p1;
    // TreeNode p2;
    public boolean isCousins(TreeNode root, int x, int y) {
        Queue<TreeNode> q=new LinkedList<>();
        if(root==null)return false;
        
        q.add(root);
        while(!q.isEmpty()){
            boolean check1=false,check2=false;
            TreeNode pos1=null;
            TreeNode pos2=null;
            int size=q.size();
            for(int i=0;i<size;i++){
                TreeNode curr=q.poll();
                if(curr.left!=null){
                    q.add(curr.left);
                    if(curr.left.val==x){
                        check1=true;
                        pos1=curr;
                    }
                    if(curr.left.val==y){
                        check2=true;
                        pos2=curr;
                    }
                }
                if(curr.right!=null){
                    q.add(curr.right);
                    if(curr.right.val==x){
                        check1=true;
                        pos1=curr;
                    }
                    if(curr.right.val==y){
                        check2=true;
                        pos2=curr;
                    }
                }
                
                
            }
            if(check1 && check2){
                if(pos1!=pos2){
                    return true;
                }
            }
            
        }
        return false;
        
        // p1=null;
        // p2=null;
        // check=false;
        // l1=-1;
        // l2=-1;
        // recursive(root,null,x,y,1);
        // if(l1!=-1 && l2!=-1 && l1==l2 && p1!=p2){
        //     return true;
        // }
        // return false;
    }
}
    // public void recursive(TreeNode root,TreeNode prev,int x,int y,int level){
    //     if(root==null)return;
    //     int lev=level;
    //     if(root.val==x){
    //         l1=lev;
    //         p1=prev;
    //     }
    //     if(root.val==y){
    //         l2=lev;
    //         p2=prev;
    //     }
    //     recursive(root.left,root,x,y,level+1);
    //     recursive(root.right,root,x,y,level+1);

    // }
