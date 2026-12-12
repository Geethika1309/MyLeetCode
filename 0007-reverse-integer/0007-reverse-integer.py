class Solution(object):
    def reverse(self, x):
        s = str(x)
        lst = []
        for i in range(len(s)):
            lst.append(s[i])
        rev = []
        rev = lst[::-1]
        ans = rev
        while len(ans) > 1 and ans[0] == '0':
            ans.pop(0)
        if rev[-1] == '-':
            ans.pop()
            ans.insert(0, '-')
        
        res_str = "".join(ans)
        if res_str[0] == '-':
            if len(res_str) > 11 or (len(res_str) == 11 and res_str > "-2147483648"):
                return 0
        else:
            if len(res_str) > 10 or (len(res_str) == 10 and res_str > "2147483647"):
                return 0
                
        return int(res_str)