class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)

        prev = [-1] * 26
        ans = 0
        for i in range(n):
            prev_occr = prev[ord(s[i]) - 97]
            left = i - prev_occr
            right = n - i
            cnt = left * right
            ans += cnt
            prev[ord(s[i]) - 97] = i

        
        return ans