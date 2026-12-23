# https://leetcode.com/u/I_Am_Weasel/
_TRANS = bytes.maketrans(ascii_lowercase.encode(), bytes(range(26)))


class Solution:
    def appealSum(self, s: str) -> int:
        st = set()
        last = {}
        curr = 0
        total = 0

        for i, ch in enumerate(s):
            st.add(ch)
            curr += i - last.get(ch, -1)
            last[ch] = i
            total += curr

        return total