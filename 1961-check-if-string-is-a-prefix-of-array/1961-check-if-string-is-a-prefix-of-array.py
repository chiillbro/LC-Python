class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(words)
        cur = 0
        for i in range(n):
            if cur == len(s):
                return True
            word = words[i]
            
            # if s[cur:cur+len(word)] != word:
            if not s.startswith(word, cur):
                return False
            else: cur += len(word)
        
        return cur == len(s)