class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        pref_sum = [nums[0]]

        pref_cost = [cost[0]]

        for i in range(1, n):
            pref_sum.append(pref_sum[-1] + nums[i])
            pref_cost.append(pref_cost[-1] + cost[i])

        # (nums[0] + nums[1] + ... + nums[r] + k * i) * (cost[l] + cost[l + 1] + ... + cost[r]).
        
        # let's write this as an expression
        # (pref_sum[r] + k.i) * cost_factor (which is simply pref_cost[r-pref_cost[l-1])

        # remember the distributive law -> (a+b).c = a.c + b.c, let's apply this here
        
        # (pref_sum[r] * cost_factor) + (k.i.cost_factor)
        
        # here there are two parts, first part is (pref_sum[r] * cost_factor) and the second part is (k.i.cost_factor)
        
        # can we see something here, the "i" which is the order of subarray, only the second part of the expression is depending on it, which is where the whole difficulty of the this problem lies.
        
        # The first part can be simply computed based on pref_sum and cost_sum values, now let's focus on second part
        
        # let's assume the given nums is of length 3, now let's expand this second part for all the 3 values of the nums
        
        # k.1.C1 + k.2.C2 + k.3.C3
        # take k out as common -> k(1.C1 + 2.C2 + 3.C3)
        
        # now, let's write this same expression as repeated addition, stacked in a triangle:
        
        # 1·C₁  =  C₁
        # 2·C₂  =  C₂  C₂
        # 3·C₃  =  C₃  C₃  C₃
        
        # if you add up by rows, we will get C1 + 2.C2 + 3.C3, which is unchanged, obviously
        # now, let's add up the same triangle by columns instead
        
        # col 1:  C₁ + C₂ + C₃
        # col 2:       C₂ + C₃
        # col 3:            C₃
        
        # it's the same total (C1 + 2.C2 + 3.C3), just regrouped. here is the entire trick, can you see something here, ***every column is just adding all the cost elements from it's start to very end***
        
        # so, we can simply put: column t = total cost[] of every element from the start of subarray t to the end of the array
        
        # so, we can just use this and the "i" dependency entirely gone, so every time we begin a new subarray at position s, charge k * (cost of everything from s to the end of the array)
        
        # I'm not saying that we cannot solve the problem with the "i" (subarray order) dependency, we can, but, based on the constraints given, which is nums.length can be upto 10^3, doing so would cost us two dimensions to keep track in our dp state which is O(n^2) * O(n) for transition which would be O(n^3) which will be 10^9 for the given constraints, which is too slow and it's a dead end, so we need a way to not bother about the k.i cost so it stops depending on order and we can just achieve O(n^2)
        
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
                
