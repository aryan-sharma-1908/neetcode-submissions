from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        win_len = len(s1)
        map1 = defaultdict(int)
        for c in s1:
            map1[c] += 1
        map2 = defaultdict(int)
        for i in range(win_len):
            map2[s2[i]] += 1

        l,r = 0,win_len 

        while r  < len(s2):
            valid = True
            for key in map1.keys():
                if map1[key] != map2[key]:
                    valid = False
                    break
            if valid:
                return True
            map2[s2[l]] -= 1 
            l += 1
            map2[s2[r]] += 1 
            r += 1
        valid = True
        for key in map1.keys():
            if map1[key] != map2[key]:
                valid = False
                break
        if valid:
            return True

        return False





