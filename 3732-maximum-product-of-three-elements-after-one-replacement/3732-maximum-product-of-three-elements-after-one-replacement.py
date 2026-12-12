class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n = len(nums)
        nums.sort()

        prod1 = abs(nums[0] * nums[1])

        prod2 = abs(nums[-1] * nums[-2])
        
        prod3 = abs(nums[0] * nums[-1])

        return max(prod1, prod2, prod3) * 10**5

        # [-89, -77, 63]

        # lo, hi = 0, n-1

        # best = float('-inf')

        # while lo < hi:
        #     num1 = nums[lo]
        #     num2 = nums[hi]

        #     prod1 = num1 * num2 * ((-10)**5)
        #     prod2 = num1 * num2 * (10**5)

        #     best = max(best, prod1, prod2)

        #     if prod1 > prod2:
        #         lo += 1
        #     else:
        #         hi -= 1
        
        # return best





