class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s_map = {}
        for letter_s in s:
            if letter_s not in s_map:
                s_map[letter_s] = 1
            else:
                s_map[letter_s] += 1
        print(s_map)
        
        for letter_t in t:
            if letter_t in s_map and s_map[letter_t] > 0:
                s_map[letter_t] -= 1
            else:
                return False

        return True        