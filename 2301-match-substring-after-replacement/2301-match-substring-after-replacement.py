class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)

        mappings_look_up = defaultdict(set)

        for u, v in mappings:
            mappings_look_up[u].add(v)
        

        for i in range(n-m+1):
            matches = 0
            for j in range(m):
                char = sub[j]
                target = s[i+j]
                if (char != target) and (target not in mappings_look_up.get(char, ())):
                    break
                matches += 1
            
            if matches == m:
                return True
        
        return False


