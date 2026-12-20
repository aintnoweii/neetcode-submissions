class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""

        res = [-1, -1]
        countT, window = {}, {}
        res_len = float("inf")

        for char_t in t:
            countT[char_t] = 1 + countT.get(char_t, 0) 
        
        have, need = 0, len(countT)
        left = 0
        for right in range(len(s)):
            window[s[right]] = 1 + window.get(s[right], 0)
            if s[right] in countT and window[s[right]] == countT[s[right]]:
                have += 1
            
            while have == need:
                curr_len = right - left + 1
                if curr_len < res_len:
                    res = [left, right]
                    res_len = curr_len
                window[s[left]] -= 1
                if s[left] in countT and window[s[left]] < countT[s[left]]:
                    have -= 1
                left += 1
        l, r = res
        return s[l: r + 1] if res_len != float("inf") else ""
