class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        res = []
        for i in range(1, n, 2):
            char = s[i-1]
            dig = s[i]

            replace_char = chr(ord(char) + int(dig))

            res.append(char)
            res.append(replace_char)
        
        if n & 1 != 0:
            res.append(s[-1])
        
        return ''.join(res)



            