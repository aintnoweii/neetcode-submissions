class Solution:
    def isPalindrome(self, s: str) -> bool:
        replaced_s = "".join(char for char in s if char.isalnum()).lower()
        for i in range(len(replaced_s) // 2): 
            if replaced_s[i] != replaced_s[-1 - i]:
                return False
        return True