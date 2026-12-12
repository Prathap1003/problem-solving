class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first_max=0
        second_max=0
        for i in nums:
            if abs(i)>first_max:
                second_max=first_max
                first_max=abs(i)
            elif abs(i)>second_max:
                second_max=abs(i)
        return first_max*second_max*100000
               

        