# Time Complexity : O(n)
# Space Complexity : O(n)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Use BFS and initiate a queue for it with root as the starting node.
#          2. At each level, check if the popped node is the first node in the queue and append it to the result list.
#          3. Since we append the right child first, the very first node in the queue will always be the right node if its available else left node.

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []
        
        q = collections.deque([root])
        res = []
        while q:
            l = len(q)
            for i in range(l):
                node = q.popleft()
                if i == 0:
                    res.append(node.val)
                if node.right:
                    q.append(node.right)
                if node.left:
                    q.append(node.left)
        return res