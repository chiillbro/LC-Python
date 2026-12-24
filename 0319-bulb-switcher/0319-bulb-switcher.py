class Solution:
    def bulbSwitch(self, n: int) -> int:
        ans = 0

        for i in range(int(math.sqrt(n))):
            if i * i < n:
                ans += 1
            

        return ans