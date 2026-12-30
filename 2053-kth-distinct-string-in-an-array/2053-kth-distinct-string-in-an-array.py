class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        od = OrderedDict()

        for s in arr:
            if s not in od:
                od[s] = 0
            
            od[s] += 1
        
        cnt = 0
        for key, val in od.items():
            if val == 1:
                cnt += 1
            
            if cnt == k:
                return key
        
        return ""