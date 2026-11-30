class Solution:
    def isPalindrome(self, s: str) -> bool:
        if not s:
            return True
        s_filtered = "".join(char.lower() for char in s if char.isalnum())
        s_reversed = s_filtered[::-1]

        for i in range(len(s_filtered)):
            if s_filtered[i] != s_reversed[i]:
                return False
        return True


