class Solution:
    def minWindow(self, s: str, t: str) -> str:
        freq_t = Counter(t)
        freq_s = {key: 0 for key in freq_t.keys()}
        minSize = len(s)
        l,r = 0,0
        ans = ""
        while r < len(s):
            if freq_s.get(s[r]) is not None:
                freq_s[s[r]] += 1
            valid = True
            for key in freq_s:
                if freq_s[key] < freq_t[key]:
                    valid = False
                    break
            while valid:
                if r-l+1 <= minSize:
                    minSize = r - l + 1
                    ans = s[l:r+1]
                if freq_s.get(s[l]) is not None:
                    freq_s[s[l]] -= 1
                    if freq_s[s[l]] < freq_t[s[l]]:
                        valid = False
                l += 1
            r += 1

        return ans
                
        