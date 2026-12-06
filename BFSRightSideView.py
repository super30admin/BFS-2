from collections import deque

class Solution:
    def rightSideView(self, root):
        # I use a queue to go through the tree level by level.
        # For each level, I keep track of the last node I visit.
        # That last node is the one visible from the right side, so I add it to the result.

        if not root:
            return []

        result = []
        queue = deque([root])

        while queue:
            size = len(queue)

            for i in range(size):
                node = queue.popleft()

                if i == size - 1:
                    result.append(node.val)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

        return result


# Time Complexity: O(n) - Each node is visited once.
# Space Complexity: O(n) - The queue can store up to O(n) nodes.