class Solution:
    def reverseWords(self, s: str) -> str:
       p = s.split()
       p.reverse()
       result = " ".join(p)
       return result

        