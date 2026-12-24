class Solution(object):
    def maximumWealth(self, accounts):
        ans = []
        sum = 0
        for i in range(len(accounts)):
            for j in range(len(accounts[i])):
                sum = sum + accounts[i][j]
            ans.append(sum)
            sum = 0
        return max(ans)
        