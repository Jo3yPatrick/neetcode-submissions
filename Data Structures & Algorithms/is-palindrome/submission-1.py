class Solution:
    def isPalindrome(self, s: str) -> bool:
        result = []

        for ch in s:
            if ch.isalnum():
                result.append(ch.lower())
        is_pal = (result == result[::-1])

        return is_pal