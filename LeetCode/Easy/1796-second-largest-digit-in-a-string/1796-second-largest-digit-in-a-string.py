class Solution:
    def secondHighest(self, s: str) -> int:
        first_largest=-1
        second_largest=-1
        val=set(s)
        for i in val:
            value=ord(i)-ord("0")
            if value>first_largest and 48<=ord(i)<=57:
                second_largest=first_largest
                first_largest=value
            elif value>second_largest and 48<=ord(i)<=57:
                second_largest=value
        return second_largest if first_largest!=second_largest else -1
        