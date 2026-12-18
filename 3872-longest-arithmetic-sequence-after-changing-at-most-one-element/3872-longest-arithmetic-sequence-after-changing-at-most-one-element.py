class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        f = [(0, 1), (nums[1]-nums[0], 2)]

        for i in range(2, n):
            diff = nums[i] - nums[i-1]
            f.append((diff, 2) if diff != f[-1][0] else (diff, f[-1][1] + 1))
        

        g = [(0, 1), (nums[-1] - nums[-2], 2)]

        for i in range(n-3, -1, -1):
            diff = nums[i+1] - nums[i]
            g.append((diff, 2) if diff != g[-1][0] else (diff, g[-1][1] + 1))
        
        g.reverse()


        best = 0

        for i in range(n):
            left_full = f[i-1][1] if i != 0 else 0
            right_full = g[i+1][1] if i != n-1 else 0
            
            if 0 < i < n-1:
                total = nums[i+1] - nums[i-1]
                if total % 2 == 0:
                    d = total // 2
                    left_cand = f[i-1][1] if d == f[i-1][0] else 1
                    right_cand = g[i+1][1] if d == g[i+1][0] else 1
                    best = max(best, left_cand+1+right_cand)
            

            best = max(best, max(left_full, right_full) + 1)
        
        return best
