class Solution(object):
    def reverseWords(self, s):
        s = s.strip()
        words = [w for w in s.strip().split(" ") if w != '']
        words.reverse()
        return " ".join(words)
        