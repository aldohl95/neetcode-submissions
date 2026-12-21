class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        n = numCourses
        adj = {i : [] for i in range(numCourses)}
        indeg = [0] * n

        for course, pre in prerequisites:
            adj[pre].append(course)
            indeg[course] += 1
        
        q = deque(i for i in range(n) if indeg[i]== 0)
        order = []

        while q:
            node = q.popleft()
            order.append(node)
            for nxt in adj[node]:
                indeg[nxt] -= 1
                if indeg[nxt] == 0:
                    q.append(nxt)
        return True if len(order) == n else False