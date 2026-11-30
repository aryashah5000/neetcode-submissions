class Solution:
    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        s = ""
        for sn in strs:
            s += str(len(sn)) + "#" + sn
        s += ","
        print(s)
        return s

        
    def decode(self, s: str) -> List[str]:
        if s == "":
            return []
        i, szs, strs = 0, [], []
        while s[i] != ",":
            cur = ""
            while s[i] != "#":
                cur += s[i]
                i += 1
            i += 1
            strs.append(s[i: i+int(cur)])
            i+=int(cur)
        return strs
