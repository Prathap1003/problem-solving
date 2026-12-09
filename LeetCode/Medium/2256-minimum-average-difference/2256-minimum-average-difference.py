class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        for i in range(1,len(nums)):
            nums[i]=nums[i]+nums[i-1]
        min_value=1000000
        index=0
        for i in range(len(nums)):
            if (len(nums)-i-1)!=0:
                current=min(min_value,abs(math.floor(nums[i]/(i+1))-math.floor((nums[-1]-nums[i])/(len(nums)-i-1))))
                if min_value>current:
                    min_value=current
                    index=i
            else:
                current=min(min_value,abs(math.floor(nums[i]/(i+1))))
                if min_value>current:
                    min_value=current
                    index=i
        return index
    