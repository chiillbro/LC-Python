class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        pref_sum = [nums[0]]

        pref_cost = [cost[0]]

        for i in range(1, n):
            pref_sum.append(pref_sum[-1] + nums[i])
            pref_cost.append(pref_cost[-1] + cost[i])
        
        dp = [0] * n
        total_cost = sum(cost)

        for r in range(n):
            cur_min = float("inf")
            for s in range(r+1):
                prev_cost = pref_cost[s-1] if s != 0 else 0
                prev_dp = dp[s-1] if s != 0 else 0
                cur_min = min(cur_min, prev_dp +
                                                pref_sum[r] * (pref_cost[r] - prev_cost) + k * (total_cost - prev_cost))

            dp[r] = cur_min
        
        return dp[-1]
                
