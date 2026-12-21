class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        n = numCourses
        indegree = [0] * n
        adj = {i : [] for i in range(n)}

        for course, pre in prerequisites:
            adj[pre].append(course)
            indegree[course] += 1

        q = deque(i for i in range(n) if indegree[i] == 0)
        order = []
        finish = 0
        

        while q:
            node = q.popleft()
            order.append(node)
            finish += 1
            for nxt in adj[node]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    q.append(nxt)
        if finish != n:
            return []
        return order
