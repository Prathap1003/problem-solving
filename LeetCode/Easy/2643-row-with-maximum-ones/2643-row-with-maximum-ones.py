class Solution:
    def rowAndMaximumOnes(self, mat: List[List[int]]) -> List[int]:
        answer=0
        index=0
        j=0
        for i in mat:
            count=i.count(1)
            if count>answer:
                answer=count
                index=j
            j+=1
        return [index,answer]

        
        