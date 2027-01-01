class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        first_max=0
        second_max=0
        index=0
        j=0
        for i in nums:
            if i >first_max:
                second_max=first_max
                first_max=i
                index=j
            elif i>second_max:
                second_max=i
            j+=1
        if first_max>=second_max*2:
            return index
        return -1
        