class Solution:
    def isPalindrome(self, s: str) -> bool:
        s="".join(char for char in s if char.isalnum()).lower()
        end_index=-1
        for i in range(len(s)):
            if s[i]!=s[end_index]:
                return False
            else:
                end_index-=1
        return True
