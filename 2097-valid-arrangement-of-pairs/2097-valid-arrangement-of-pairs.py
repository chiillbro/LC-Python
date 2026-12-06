class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        degree = defaultdict(int)

        for start, end in pairs:
            graph[start].append(end)
            degree[start] += 1
            degree[end] -= 1

        
        start_node = pairs[0][0]

        for node, count in degree.items():
            if count == 1:
                start_node = node
                break
        
        stack = [start_node]
        ans = []

        while stack:
            node = stack[-1]

            if graph[node]:
                stack.append(graph[node].pop())
            else:
                ans.append(stack.pop())
        
        ans.reverse()

        return [[a, b] for a, b in zip(ans, ans[1:])]