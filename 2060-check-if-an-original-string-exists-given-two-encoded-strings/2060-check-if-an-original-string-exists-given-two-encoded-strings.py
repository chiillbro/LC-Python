class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n = len(s1)
        m = len(s2)

        def run_sums(s, i):
            k = i

            while k < len(s) and s[k].isdigit():
                k += 1
            
            def partitions(start):
                if start == k:
                    return {0}
                
                acc = set()
                for end in range(start+1, k+1):
                    val = int(s[start:end])
                    for rest in partitions(end):
                        acc.add(val+rest)
                
                return acc
            
            return partitions(i), k
        
        @lru_cache(maxsize=None)
        def solve(i, j, diff):
            if i == n and j == m:
                return diff == 0
            

            if diff == 0:
                if i < n and s1[i].isdigit():
                    sums, k = run_sums(s1, i)
                    return any(solve(k, j, x) for x in sums)
                
                if j < m and s2[j].isdigit():
                    sums, k = run_sums(s2, j)
                    return any(solve(i, k, -y) for y in sums)
                
                if i < n and j < m and s1[i] == s2[j]:
                    return solve(i+1, j+1, 0)

                return False
            
            if diff > 0:
                if j == m:
                    return False
                if s2[j].isdigit():
                    sums, k = run_sums(s2, j)
                    return any(solve(i, k, diff-y) for y in sums)
                
                return solve(i, j+1, diff-1)

            if i == n: return False
            if s1[i].isdigit():
                sums, k = run_sums(s1, i)
                return any(solve(k, j, diff+x) for x in sums)
            
            return solve(i+1, j, diff+1)

        
        return solve(0, 0, 0)