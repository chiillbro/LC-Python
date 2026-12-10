class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        n = len(nums)
        m = len(operations)

        nums_to_idx = {num: i for i, num in enumerate(nums)}

        # ans = nums.copy()


        for orig, replace in operations:
            idx = nums_to_idx[orig]

            nums[idx] = replace
            nums_to_idx[replace] = idx
            del nums_to_idx[orig]
        

        return nums