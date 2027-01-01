class Solution:
    def sumDivisibleByK(self, nums: List[int], k: int) -> int:
        dic=collections.Counter(nums)
        answer=0
        for key,value in dic.items():
            print(key,value)
            if value%k==0:
                answer+=(value*key)
        return answer
        