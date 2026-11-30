class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ch_freq = [0] * 26
        l,r,res,most_freq = 0,0,0,0
        
        while r < len(s):
            i = ord(s[r]) % 26
            ch_freq[i] += 1
            most_freq = max(ch_freq[i],most_freq) 
            
            if r - l + 1 - most_freq <= k:
                res = max(r-l+1,res)
            else:
                while l < r:
                    j = ord(s[l]) % 26
                    ch_freq[j] -= 1
                    l += 1
                    most_freq = max(ch_freq)
                    if r - l + 1 - most_freq <= k:
                        break
            r += 1

        return res