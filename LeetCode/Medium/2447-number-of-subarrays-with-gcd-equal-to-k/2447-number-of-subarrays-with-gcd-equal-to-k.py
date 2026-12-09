class Solution:
    def subarrayGCD(self, nums: list[int], k: int) -> int:
        subarray_count=0
        for i in range(len(nums)):
            gcd=0
            for j in range(i,len(nums)):
                gcd=math.gcd(gcd,nums[j])
                if gcd==k:
                    subarray_count+=1
        return subarray_count
        