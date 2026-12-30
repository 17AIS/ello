class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return ""
        encode = strs[0] + '∞'
        for i in range(1, len(strs)):
            encode += strs[i] + '∞'

        return encode 

    def decode(self, s: str) -> List[str]:
        if s == "":
            return []
        new = s.split('∞')
        return new[:-1]
