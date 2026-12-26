class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        states = set()

        # total number of bulb combinations (on/off = 2 posibilities for every switch) = 2^(total number of switches) = 2^4 = 16

        # 0 to 15 = 16
        # since 0 to 15 integers are 4 bit binaries, I can just assume a set bit as the "on" indicator of that switch, so basically what I mean is I'm assuming the integer as a mask to track states of all 4 switches 
        for mask in range(16):
            k = bin(mask).count('1')
            
            if k <= presses and k % 2 == presses % 2:
                bulbs = [1] * n
                for i in range(n):
                    label = i+1 # bulb counting starts from 1
                    flips = 0
                    if mask & 1: # switch 1
                        flips += 1

                    if mask & 2 and label % 2 == 0: # switch 2 and even labels constraint
                        flips += 1

                    if mask & 4 and label % 2 == 1: # switch 3 and odd labels constraint
                        flips += 1

                    if mask & 8 and label % 3 == 1: # switch 4 and divisible by 3 leaving reminder 1 constraint
                        flips += 1
                
                    if flips % 2:
                        bulbs[i] = 0
                
                states.add(tuple(bulbs))
        

        return len(states)

