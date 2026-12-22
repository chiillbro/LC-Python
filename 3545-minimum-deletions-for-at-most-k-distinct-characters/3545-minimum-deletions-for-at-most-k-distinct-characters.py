class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # s -> str, only lowercase letters
        # k: int

        counter = Counter(s)

        if len(counter) <= k:
            return 0

        res = 0
        while len(counter) > k:
            lowest = min(counter.values())
            to_remove = None
            for i, v in counter.items():
                if v == lowest:
                    to_remove = i
                    break

            counter[to_remove] -= 1
            if not counter[to_remove]:
                counter.pop(to_remove)

            res += 1

        return res
        