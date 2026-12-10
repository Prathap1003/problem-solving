class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        j=0
        dic={}
        for value in nums:
            dic[value]=j
            j+=1
        for val,sollu in operations:
            value=dic.pop(val)
            dic[sollu]=value
        result=dict(sorted(dic.items(),key=lambda x:x[1]))
        for key,value in dic.items():
            nums[value]=key
        return nums


        