class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)

        mappings_look_up = defaultdict(set)

        for u, v in mappings:
            mappings_look_up[u].add(v)
        

        for i in range(n-m+1):
            to_compare = s[i:i+m]
            matches = 0
            for char, target in zip(sub, to_compare):
                if (char != target) and (target not in mappings_look_up[char]):
                    break
                matches += 1
            
            if matches == m:
                return True
        
        return False


