class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        lst=set(nums)
        for i in nums:
            value=int("".join(reversed(str(i))))
            if value not in lst:
                return i
        return -1

        