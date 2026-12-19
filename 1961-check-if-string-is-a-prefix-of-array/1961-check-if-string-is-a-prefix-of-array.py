class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        ws = ""

        for i in words:
            ws += i
            if ws == s:
                return (True)
                break
            if len(ws) > len(s):
                return (False)
                break
        else:
            return (False)
        