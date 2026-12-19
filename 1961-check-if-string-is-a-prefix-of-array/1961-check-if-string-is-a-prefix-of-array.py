class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(words)
        cur = 0
        for i in range(n):
            word = words[i]
            print(word)
            print(s[cur:cur+len(word)])
            if cur == len(s):
                return True
            elif s[cur:cur+len(word)] != word:
                return False
            else: cur += len(word)
        
        return cur == len(s)