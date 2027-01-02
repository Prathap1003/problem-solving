class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        dic={0:1}
        value=0
        count=0
        for i in range(len(nums)):
            value+=nums[i]
            if value-k in dic:
                count+=dic[value-k]
            dic[value]=dic.get(value,0)+1
        return count

        