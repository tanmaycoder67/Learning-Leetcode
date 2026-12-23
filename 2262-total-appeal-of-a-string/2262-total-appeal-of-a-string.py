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