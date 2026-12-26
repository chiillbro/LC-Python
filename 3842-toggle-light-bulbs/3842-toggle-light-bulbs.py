class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulbs_counter = Counter(bulbs)
        ans = []

        for key, value in bulbs_counter.items():
            if value & 1:
                ans.append(key)
        

        ans.sort()
        return ans
