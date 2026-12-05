class Solution:
    def resultingString(self, s: str) -> str:
        n = len(s)
        stack = [s[0]]

        for i in range(1, n):
            if stack and (abs(ord(s[i]) - ord(stack[-1])) == 1 or abs(ord(s[i]) - ord(stack[-1])) == 25):
                stack.pop()
            else:
                stack.append(s[i])
        

        return ''.join(stack)

