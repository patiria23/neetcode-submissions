class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # check if there are more edges that nodes - 1
        # indicates that there are islands
        if len(edges) > (n - 1):
            return False
        
        # create adjacency list
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visit = set()
        def dfs(node, par):
            if node in visit:
                return False
            
            visit.add(node)
            # loop through neighbors
            for nei in adj[node]:
                # skip parent
                if nei == par:
                    continue
                if not dfs(nei, node):
                    return False
            
            return True
        
        return dfs(0, -1) and len(visit) == n


        