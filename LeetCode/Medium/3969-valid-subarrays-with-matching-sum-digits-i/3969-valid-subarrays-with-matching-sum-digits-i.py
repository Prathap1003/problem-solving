class Solution:
    def countValidSubarrays(self, nums: list[int], x: int) -> int:
        count=0
        for i in range(len(nums)):
            value=0
            for j in range(i,len(nums)):
                value+=nums[j]
                if value%10==x==value//(10**int(math.log10(value))) or value==x:
                    count+=1
        return count
                

        