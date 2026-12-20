# Time Complexity : O(n)
# Space Complexity : O(h)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Initiate global variables to keep track of two parents and two levels.
#          2. Base check if both have been found so we can return early and avoid extra recursive calls.
#          3. When x or y are found, record the parent and the current level. After calling the _dfs function, return the result in bool based on the condition that both aprents are different and levels are same.


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isCousins(self, root: TreeNode | None, x: int, y: int) -> bool:
        self.parentX = None
        self.parentY = None
        self.lX = -1
        self.lY = -1

        def _dfs(parent, node, level):
            if not node or (self.lX != -1 and self.lY != -1):
                return
            
            if node.val == x:
                self.parentX = parent
                self.lX = level
            if node.val == y:
                self.parentY = parent
                self.lY = level
            
            _dfs(node, node.left, level + 1)
            _dfs(node, node.right, level + 1)

        _dfs(None, root, 0)
        return self.parentX != self.parentY and self.lX == self.lY

