class Solution:
    def minimumBuckets(self, hamsters: str) -> int:

        n = len(hamsters)
        last_bucket = -5
        buckets_cnt = 0

        for i in range(n):
            cur = hamsters[i]

            if cur != "H" or i-1 == last_bucket:
                continue
            
            if i+1 < n and hamsters[i+1] == ".":
                last_bucket = i+1
                buckets_cnt += 1
            elif i-1 >= 0 and hamsters[i-1] == "." and i-1 != last_bucket:
                last_bucket = i-1
                buckets_cnt += 1
            else:
                return -1
        
        return buckets_cnt