class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        

        group_edges = []
        item_edges = []

        for a in range(n):
            for b in beforeItems[a]:
                if group[a] != group[b]:
                    group_edges.append((group[b], group[a]))
                item_edges.append((b, a))
        

        def topo_sort(edges, num_nodes):
            adj_list = defaultdict(list)
            in_degree = [0] * num_nodes

            for u,v in edges:
                in_degree[v] += 1
                adj_list[u].append(v)
        
            queue = deque([])

            for i in range(num_nodes):
                if in_degree[i] == 0:
                    queue.append(i)
            
            prec_order = []

            while queue:
                current = queue.popleft()
                prec_order.append(current)

                for neigh in adj_list[current]:
                    in_degree[neigh] -= 1
                    if in_degree[neigh] == 0:
                        queue.append(neigh)
            

            if len(prec_order) != num_nodes:
                return -1
            
            return prec_order


        group_order = topo_sort(group_edges, m)
        item_order = topo_sort(item_edges, n)

        if group_order == -1 or item_order == -1:
            return []
            
        groups_to_items = defaultdict(list)

        for item in item_order:
            groups_to_items[group[item]].append(item)

            
        ans = []

        for g in group_order:
            ans.extend(groups_to_items[g])
            
        return ans