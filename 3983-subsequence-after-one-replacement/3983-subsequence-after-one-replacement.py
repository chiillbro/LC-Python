class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(t)
        m = len(s)

        if m > n:
            return False

        # j = 0
        # last_matched_idx = 0
        # unmatches = 0

        # for i in range(m):
        #     if (unmatches > 1) or (n-1-j < m-1-i):
        #         return False

        #     while j < n and t[j] != s[i]:
        #         j += 1

        #     if j < n:
        #         last_matched_idx = j
        #         j += 1
        #     else:
        #         j = last_matched_idx + 1
        #         unmatches += 1
        

        # return unmatches <= 1


        L = [float("inf")] * m
        j = 0
        for i in range(m):
            while j < n and s[i] != t[j]:
                j += 1
            
            if j < n:
                L[i] = j + 1
                j += 1
        

        R = [-1] * m
        j = n-1

        for i in range(m-1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1
            
            if j >= 0:
                R[i] = j
                j -= 1
        
        for p in range(m):
            left = L[p-1] if p > 0 else 0
            right = R[p+1] if p < m-1 else n
            if left < right: return True
        
        return False