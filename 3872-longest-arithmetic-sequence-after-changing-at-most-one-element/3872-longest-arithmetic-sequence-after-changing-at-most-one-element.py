class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        f = [(0, 1), (nums[1] - nums[0], 2)]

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
            left = f[i-1][1] if i != 0 else 0
            right = g[i+1][1] if i != n-1 else 0
            cand = max(left, right) + 1

            # can_bridge = False
            if 0 < i < n-1:
                total = nums[i+1] - nums[i-1]
                if total % 2 == 0:
                    d = total // 2
                    # left_ok = f[i-1][1] == 1 or f[i-1][0] == d
                    # right_ok = g[i+1][1] == 1 or g[i+1][0] == d
                    # can_bridge = left_ok and right_ok
                    lc = f[i-1][1] if f[i-1][0] == d else 1
                    rc = g[i+1][1] if g[i+1][0] == d else 1
                    cand = max(cand, lc + 1 + rc)

            # best = max(best, left + right + 1 if can_bridge else max(left, right) + 1)
            best = max(best, cand)

        return best

