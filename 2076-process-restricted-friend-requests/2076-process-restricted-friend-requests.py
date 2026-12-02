class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        uf = DSU(n)

        res = []
        for u, v in requests:
            blocked = False
            for x, y in restrictions:
                if (uf.find(u) == uf.find(x) and uf.find(v) == uf.find(y)) or (uf.find(u) == uf.find(y) and uf.find(v) == uf.find(x)):
                    blocked = True
                    break
            
            res.append(not blocked)
            if not blocked:
                uf.union(u, v)
        

        return res


class DSU:

    def __init__(self, n: int):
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