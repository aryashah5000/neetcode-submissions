class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        for i in range(len(strs)):
            s += str(len(strs[i])) + ' ' + strs[i] + ' '
        print(s)
        return s
    def decode(self, s: str) -> List[str]:
        res = []
        rge = 0
        i = 0
        while i < len(s):
            num = ''
            while s[i] != ' ' and i < len(s):
                num += s[i]
                i+=1
            if num == '0 ':
                res.append("")
                i+=1
            else:
                print(num)
                res.append(s[i+1: i + int(num) + 1])
                i += int(num) + 2
        return res
