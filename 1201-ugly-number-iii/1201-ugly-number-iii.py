class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # min_num = min(a, b, c)
        # n -= 1
        # for num in range(min_num+1, 10**9+1):
        #     if n == 0:
        #         return num-1
        #     if (num % a == 0) or (num % b == 0) or (num % c == 0):
        #         n -= 1


        def count(x):
            return (x//a) + (x//b) + (x//c) - (x//math.lcm(a, b)) - (x//math.lcm(b, c)) - (x//math.lcm(c, a)) + (x//math.lcm(a, b, c))

        
        lo, hi = 1, 2*10**9

        while lo < hi:
            mid = (lo + hi) // 2

            if count(mid) >= n:
                hi = mid
            else:
                lo = mid + 1

        return hi            