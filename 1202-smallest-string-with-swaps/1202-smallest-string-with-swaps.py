from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        uf = DSU(n)
        
        
        for u, v in pairs:
            uf.union(u, v)
        
        
        root_indices = defaultdict(list)
        
        for i in range(n):
            root = uf.find(i)
            
            if root not in root_indices:
                root_indices[root] = []
            root_indices[root].append(i)
        
        
        res = [0] * n
        
        for indices in root_indices.values():
            sorted_idx = sorted(indices, key=lambda i: s[i])
            for orig_ind, new_ind in zip(indices, sorted_idx):
                res[orig_ind] = s[new_ind]
        
        
        return ''.join(res)
        
        
class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x: int):
        root = x
        
        while root != self.parent[root]:
            root = self.parent[root]
        
        
        while x != root:
            nxt = self.parent[x]
            self.parent[x] = root
            x = nxt
        
        return root
    

    def union(self, x: int, y: int):
        root_x = self.find(x)
        root_y = self.find(y)
        
        
        if root_x == root_y:
            return False
    
        if self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        elif self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1
        
        return True