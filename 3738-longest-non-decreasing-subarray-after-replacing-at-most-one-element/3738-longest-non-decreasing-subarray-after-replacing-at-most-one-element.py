class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        # immediate intuition after hearing these words (subarray, finding longest) -> sliding window

        n = len(nums)

        if n <= 2:
            return n


        # l = 0
        # r = 1

        # longest_len = 1

        # while l < n:
        #     while r < n and nums[r] >= nums[r-1]:
        #         r += 1
            
        #     use_operation = -1
        #     if 1 <= r < n-1 and nums[r+1] >= nums[r-1]:
        #         use_operation = r
        #         r += 2

        #         while r < n and nums[r] >= nums[r-1]:
        #             r += 1
                
        #     r -= 1

        #     if use_operation != -1:
        #         longest_len = max(longest_len, r-l+1)
        #         l = use_operation
            
        #     else:
        #         l = r + 2
        #         longest_len = max(longest_len, r-l+1+1)
            
        #     r += 2
        

        # return longest_len


        f = [0] * n
        f[0] = 1
        
        for i in range(1, n):
            f[i] = f[i-1] + 1 if nums[i] >= nums[i-1] else 1
        
        g = [0] * n
        g[-1] = 1
        
        for i in range(n-2, -1, -1):
            g[i] = g[i+1] + 1 if nums[i] <= nums[i+1] else 1
        
        best = 0
        
        for i in range(n):
            # if i == 0:
            #     best = max(best, g[i+1] + 1)
            # elif i == n-1:
            #     best = max(best, f[i-1] + 1)
            # elif nums[i+1] >= nums[i-1]:
            #     best = max(best, f[i-1] + 1 + g[i+1])
            # else:
            #     best = max(best, f[i-1] + 1, g[i+1] + 1)

            left = f[i-1] if i != 0 else 0
            right = g[i+1] if i != n-1 else 0
            can_bridge = 0 < i < n-1 and nums[i-1] <= nums[i+1]
            
            best = max(best, left + right + 1 if can_bridge else max(left, right) + 1)
            
            
        return best

