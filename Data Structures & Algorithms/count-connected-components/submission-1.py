class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # create adjacency list and add both direction edges to it
        adj = [[] for _ in range(n)]

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        visit = [False] * n

        # using dfs to flood an entire component
        def dfs(node):
            for nei in adj[node]:
                if not visit[nei]:
                    visit[nei] = True
                    dfs(nei)
        
        res = 0
        for node in range(n):
            if not visit[node]:
                visit[node] = True
                res += 1
                dfs(node)
        return res

        