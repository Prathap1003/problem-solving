class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        '''
        1 1+2 1+2+3 1+2+3+4
        1 2 6 24
        1 24 12 4
        '''
        suffix_product=[]
        preffix_product=[]
        value=1
        for i in nums:
            value*=i
            preffix_product.append(value)
        value=1
        for i in range(len(nums)-1,-1,-1):
            value*=nums[i]
            suffix_product.append(value)
        suffix_product=suffix_product[::-1]
        answer=[suffix_product[1]]
        print(preffix_product)
        print(suffix_product)
        for i in range(1,len(nums)-1):
            ans=preffix_product[i-1]*suffix_product[i+1]
            answer.append(ans)
        answer.append(preffix_product[-2])
        return answer
