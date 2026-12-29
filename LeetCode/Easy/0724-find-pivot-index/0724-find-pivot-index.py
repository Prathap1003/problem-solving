class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        value=sum(nums)
        answer=0
        for i in range(len(nums)):
            if answer==(value-answer-nums[i]):
                return i
            answer+=nums[i]
        return -1
        