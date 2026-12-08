class Solution:
    def percentageLetter(self, s: str, letter: str) -> int:
        n=len(s)
        count=s.count(letter)
        return math.floor((count/n)*100)