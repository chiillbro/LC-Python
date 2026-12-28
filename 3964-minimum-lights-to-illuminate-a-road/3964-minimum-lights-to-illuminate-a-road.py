class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)

        segments = []

        for i in range(n):
            v = lights[i]
            if v > 0:
                segments.append([max(0, i-v), min(n-1, i+v)])


        merged_segments = self.merge_intervals(segments)
        print("merged_segments", merged_segments)
        
        ans = 0
        cur_start = 0
        for segment in merged_segments:
            if cur_start >= n:
                return ans
            i, j = segment
            print("i, j", i, j)
            cnt = i - cur_start
            if cnt <= 0:
                cur_start = j+1
                continue

            print("reached", cnt)
            ans += cnt // 3
            if (cnt % 3) != 0:
                ans += 1

            cur_start = j+1

        cur_start = max(cur_start, merged_segments[-1][1] if merged_segments else 0)
        ans += (n-cur_start) // 3
        if (n-cur_start) % 3 != 0:
            ans += 1
    
        return ans

    def merge_intervals(self, intervals):
        if not intervals:
            return []

        # Sort intervals based on the start value
        intervals.sort(key=lambda x: x[0])

        merged = [intervals[0]]

        for start, end in intervals[1:]:
            last_end = merged[-1][1]

            # If the current interval overlaps with the last merged interval, extend it
            if start <= last_end:
                merged[-1][1] = max(last_end, end)
            else:
                merged.append([start, end])

        return merged

