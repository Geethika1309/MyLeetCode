class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        rev = 0
        n = x
        while(x > 0):
            lastdgt = x % 10
            rev = rev * 10 + lastdgt
            x = x // 10
        if (rev == n): 
            return True
        else:
            return False
        