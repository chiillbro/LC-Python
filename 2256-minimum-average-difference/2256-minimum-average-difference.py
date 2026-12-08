class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        # [1, 2, 3, 4, 5, 6, 7]

        # i = 2

        # i+1 = 3 (1, 2, 3)

        # n-i-1 = 7-2-1 = 4 (4, 5, 6, 7)


        # [1, 3, 6, 10, 15, 21, 28]

        # pref[i] / i+1

        # pref[n-1] - pref[i]

        n = len(nums)

        pref = [nums[0]]

        for i in range(1, n):
            pref.append(pref[i-1] + nums[i])
        
        best = float('inf')
        best_idx = -1
        for i in range(n):
            first_avg = pref[i] // (i+1)
            second_avg = ((pref[n-1] - pref[i]) // (n-i-1)) if i != (n-1) else 0

        
            cur_avg_diff = abs(first_avg - second_avg)
            if cur_avg_diff < best:
                best = cur_avg_diff
                best_idx = i
    
        return best_idx