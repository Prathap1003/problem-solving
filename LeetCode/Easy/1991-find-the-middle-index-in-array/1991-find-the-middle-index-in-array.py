class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:
        answer=sum(nums)
        value=0
        for i in range(len(nums)):
            if answer-value-nums[i]==value:
                return i
            value+=nums[i]
        return -1
        