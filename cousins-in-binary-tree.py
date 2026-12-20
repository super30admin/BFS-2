# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isCousins(self, root: TreeNode | None, x: int, y: int) -> bool:
        q=deque()
        parentQ=deque()
        q.append(root)
        parentQ.append(None)

        
        x_found=False
        y_found=False
        x_parent=None
        y_parent=None

        while q:
            size=len(q)
            for _ in range(size):
                curr=q.popleft()
                parent=parentQ.popleft()

                if curr.val==x:
                    x_found=True
                    x_parent=parent
                if curr.val==y:
                    y_found=True
                    y_parent=parent
                if curr.left is not None:
                    q.append(curr.left)
                    parentQ.append(curr)
                if curr.right is not None:
                    q.append(curr.right)
                    parentQ.append(curr)
            if x_found and y_found:
                if x_parent!=y_parent:
                    return True
            if x_found or y_found:
                return False
        return False

        