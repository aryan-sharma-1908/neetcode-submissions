class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        freq_t = Counter(t)
        have,need = 0,len(freq_t)
        freq_s = {key: 0 for key in freq_t.keys()}
        start,end = 0,float('inf')
        l,r = 0,0
        while r < len(s):
            if freq_s.get(s[r]) is not None:
                freq_s[s[r]] += 1
                if freq_s[s[r]] == freq_t[s[r]]:
                    have += 1
        
            while have == need:
                if r-l+1 <= end-start+1:
                    start = l
                    end = r
                if freq_s.get(s[l]) is not None:
                    freq_s[s[l]] -= 1
                    if freq_s[s[l]] < freq_t[s[l]]:
                        have -= 1
                l += 1
            r += 1

        return s[start:end+1] if not math.isinf(end) else ""
                
        