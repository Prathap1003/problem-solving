class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        s=set()
        for i in bulbs:
            if i not in s:
                s.add(i)
            else:
                s.remove(i)
        return sorted(list(s))