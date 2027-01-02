class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        value=0
        answer=-10000000
        for i in range(len(nums)):
            value+=nums[i]
            if value<0:
                pass
                value=0
            else:
                answer=max(answer,value)
        return answer if answer!=-10000000 else max(nums)


        