# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        output = []
        q = deque()
        q.append(root)

        while q:
            qlen = len(q)
            for i in range(qlen):
                node = q.popleft()
                if node:
                    q.append(node.left)
                    q.append(node.right)
                    output.append(node.val)
        
        heapq.heapify(output)
        while k > 1:
            heapq.heappop(output)
            k -= 1
        return heapq.heappop(output)