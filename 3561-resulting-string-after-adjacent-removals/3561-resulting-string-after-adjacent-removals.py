class Solution:
    def resultingString(self, s: str) -> str:
        n = len(s)
        stack = [s[0]]

        for i in range(1, n):
            append = True
            if stack:
                diff = abs(ord(s[i]) - ord(stack[-1]))
                if diff == 1 or diff == 25:
                    stack.pop()
                    append = False
            
            if append:  stack.append(s[i])
        

        return ''.join(stack)

