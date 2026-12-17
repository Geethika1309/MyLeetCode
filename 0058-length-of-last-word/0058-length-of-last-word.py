class Solution(object):
    def lengthOfLastWord(self, s):
        words = [w for w in s.strip().split(" ") if w!='']
        return len(words[-1])
        