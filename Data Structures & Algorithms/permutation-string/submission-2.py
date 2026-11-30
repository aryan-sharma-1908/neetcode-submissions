from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        win_len = len(s1)
        map1 = [0] * 26
        for c in s1:
            map1[ord(c) - ord('a')] += 1
        map2 = [0] * 26
        for i in range(win_len):
            map2[ord(s2[i]) - ord('a')] += 1

        l,r = 0,win_len 

        while r  < len(s2):
            valid = True
            for i in range(26):
                if map1[i] != map2[i]:
                    valid = False
                    break
            if valid:
                return True
            map2[ord(s2[l]) - ord('a')] -= 1 
            l += 1
            map2[ord(s2[r]) - ord('a')] += 1 
            r += 1
        valid = True
        for i in range(26):
            if map1[i] != map2[i]:
                valid = False
                break
        if valid:
            return True

        return False





