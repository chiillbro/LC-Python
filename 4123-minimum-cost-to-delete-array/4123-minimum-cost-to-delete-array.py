class Solution:
    def minCost(self, nums: list[int]) -> int:
        n = len(nums)

        total_sum = sum(nums)

        freed_sum = 0
        min_pos = float("inf")
        pos_count = 0
        max_nonpos = float("-inf")

        for i in range(1, n-1):
            if nums[i] > 0:
                pos_count += 1
                min_pos = min(min_pos, nums[i])
                freed_sum += nums[i]
            else:
                max_nonpos = max(max_nonpos, nums[i])
        
        parity = n % 2

        cost = total_sum - freed_sum

        if pos_count % 2 != parity:
            if pos_count == 0:
                cost += -max_nonpos
            elif pos_count == n-2:
                cost += min_pos
            else:
                cost += min(min_pos, -max_nonpos)

        return cost

