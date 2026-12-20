class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        stack = [0]

        maxes = 0

        for i in range(1, n):
            while stack and nums[i] > nums[stack[-1]]:
                idx = stack.pop()
                left = -1 if not stack else stack[-1]
                cnt = (idx - left) * (i - idx)
                maxes += cnt * nums[idx]
            
            stack.append(i)
        
        while stack:
            idx = stack.pop()
            left = -1 if not stack else stack[-1]
            cnt = (idx - left) * (n - idx)
            maxes += cnt * nums[idx]
        
        stack.append(0)

        mins = 0

        for i in range(1, n):
            while stack and nums[i] <= nums[stack[-1]]:
                idx = stack.pop()
                left = -1 if not stack else stack[-1]
                cnt = (idx - left) * (i - idx)
                mins += cnt * nums[idx]
            
            stack.append(i)
        
        while stack:
            idx = stack.pop()
            left = -1 if not stack else stack[-1]
            cnt = (idx - left) * (n - idx)
            mins += cnt * nums[idx]        


        return maxes - mins