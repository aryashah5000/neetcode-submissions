class Solution:
    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        s = ""
        for sn in strs:
            s += str(len(sn))
            s += ","
        s += "#"
        for sn in strs:
            s += sn
        return s

        
    def decode(self, s: str) -> List[str]:
        if s == "":
            return []
        i, szs, strs = 0, [], []
        while s[i] != "#":
            cur = ""
            while s[i] != ",":
                cur += s[i]
                i += 1
            szs.append(int(cur))
            i += 1
        i += 1

        for sz in szs:
            strs.append(s[i: i+sz])
            i += sz
        return strs
