from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or not s:
            return ""
            
        cnt = Counter(t)
        window = {}
        have, need = 0, len(cnt)
        res, res_len = [-1, -1], float("inf")
        left = 0
        
        for right, c in enumerate(s):
            window[c] = window.get(c, 0) + 1
            
            if c in cnt and window[c] == cnt[c]:
                have += 1
                
            while have == need:
                if (right - left + 1) < res_len:
                    res = [left, right]
                    res_len = right - left + 1
                    
                window[s[left]] -= 1
                if s[left] in cnt and window[s[left]] < cnt[s[left]]:
                    have -= 1
                left += 1
                
        l, r = res
        return s[l:r+1] if res_len != float("inf") else ""
