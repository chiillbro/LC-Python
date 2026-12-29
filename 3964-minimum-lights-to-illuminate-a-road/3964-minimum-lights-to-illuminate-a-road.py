class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)


        # *** Merge Intervals approach (TC - O(n log n)) ****

        # segments = []

        # for i in range(n):
        #     v = lights[i]
        #     if v > 0:
        #         segments.append([max(0, i-v), min(n-1, i+v)])


        # merged_segments = self.merge_intervals(segments)
        
        # ans = 0
        # cur_start = 0
        # for segment in merged_segments:
        #     if cur_start >= n:
        #         return ans
        #     i, j = segment
        #     cnt = i - cur_start
        #     if cnt <= 0:
        #         cur_start = j+1
        #         continue

        #     # ans += cnt // 3
        #     # if (cnt % 3) != 0:
        #     #     ans += 1
        #     ans += math.ceil(cnt / 3)

        #     cur_start = j+1

        # # ans += (n-cur_start) // 3
        # # if (n-cur_start) % 3 != 0:
        # #     ans += 1
        # ans += math.ceil((n-cur_start)/3)
    
        # return ans




        # ******** Difference Array + Greedy approach (TC - O(n))

        diff = [0] * (n+1)

        for i, v in enumerate(lights):
            if v <= 0:
                continue
            diff[max(0, i-v)] += 1
            diff[min(n, i+v+1)] -= 1
        
        diff[n] += 1

        seg_len = 0
        is_lit = 0
        ans = 0

        for d in diff:
            is_lit += d

            if is_lit > 0:
                ans += (seg_len + 2) // 3
                seg_len = 0
            else:
                seg_len += 1
        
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

