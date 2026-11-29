class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        uf = DSU(n)
        ans = []
        for u, v in requests:
            blocked = False
            for x, y in restrictions:
                if (uf.find(x) == uf.find(u) and uf.find(y) == uf.find(v)) or (uf.find(y) == uf.find(u) and uf.find(x) == uf.find(v)):
                    blocked = True
                    break
            
            if not blocked:
                uf.union(u, v)
            
            ans.append(not blocked)
        
        return ans
    

class DSU:
    def __init__(self, n: int):
        self.parent = [i for i in range(n)]
    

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
        

        self.parent[root_y] = root_x

        return True