class Solution:
    def minimumBuckets(self, hamsters: str) -> int:

        n = len(hamsters)
        cnt = set()

        for i in range(n):
            cur = hamsters[i]

            if cur == "H":
                if i-1 in cnt or i+1 in cnt:
                    continue
                if i+1 < n and hamsters[i+1] == "." and i+1 not in cnt:
                    cnt.add(i+1)
                elif i-1 >= 0 and hamsters[i-1] == "." and i-1 not in cnt:
                    cnt.add(i-1)
                else:
                    return -1
        
        return len(cnt)
        

                    
            
