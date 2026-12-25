class Solution(object):
    def isPalindrome(self, s):
        new = ''.join(c.lower() for c in s if c.isalnum())
        return new == new[::-1]