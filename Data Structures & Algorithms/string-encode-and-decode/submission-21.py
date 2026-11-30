class Solution:
    seen = {}
    def encode(self, strs: List[str]) -> str:
        if(strs and "".join(strs) != ""):
            return " # ".join(strs)
        elif (strs and "".join(strs) == ""):
            return " # "
        return str(None)
    def decode(self, s: str) -> List[str]:
        print(s)
        if (s == " # "):
            return [""]
        elif (s != "None"):
            return s.split(" # ")
        return []