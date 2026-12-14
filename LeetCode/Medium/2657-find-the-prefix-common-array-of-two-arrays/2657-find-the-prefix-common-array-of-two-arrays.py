class Solution:
    def findThePrefixCommonArray(self, A: List[int], B: List[int]) -> List[int]:
        dic={}
        answer=[]
        for i in range(len(A)):
            dic[i]=set()
            for j in range(0,i+1):
                dic[i].add(A[j])
                dic[i].add(B[j])
        check=2
        for key,value in dic.items():
            answer.append(check-len(value))
            check+=2
        return answer
            
        