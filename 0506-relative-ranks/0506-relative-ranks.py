class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        ranks = {}
        s = sorted(score)
        s = s[::-1]
        for i in range(len(s)):
            ranks[s[i]] = i + 1
        ans = []
        for sc in score:
            if ranks[sc] == 1:
                ans.append("Gold Medal")
            elif ranks[sc] == 2:
                ans.append("Silver Medal")
            elif ranks[sc] == 3:
                ans.append("Bronze Medal")
            else:
                ans.append(str(ranks[sc]))
        return ans
        