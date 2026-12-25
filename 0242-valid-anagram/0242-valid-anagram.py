class Solution(object):
    def isAnagram(self, s, t):
        S = sorted(list(s))
        T = sorted(list(t))
        return S==T
        