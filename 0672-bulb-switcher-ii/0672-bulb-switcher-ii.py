class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        states = set()
        for mask in range(16):
            k = bin(mask).count("1")

            if k <= presses and k % 2 == presses % 2:
                bulbs = [1] * n
                for i in range(n):
                    label = i+1
                    flips = 0
                    if mask & 1:
                        flips += 1
                    
                    if mask & 2 and label % 2 == 0:
                        flips += 1
                    if mask & 4 and label % 2 == 1:
                        flips += 1
                    
                    if mask & 8 and label % 3 == 1:
                        flips += 1
                    

                    if flips % 2:
                        bulbs[i] = 0
                    

                states.add(tuple(bulbs))
            

        return len(states)

