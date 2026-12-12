class Solution:
    def reverseWords(self, s: str) -> str:
        r=" ".join(s.split()[::-1])
        return(r)
        