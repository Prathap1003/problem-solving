class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        string=""
        for i in words:
            string+=i
            if s==string:
                return True
        return False
