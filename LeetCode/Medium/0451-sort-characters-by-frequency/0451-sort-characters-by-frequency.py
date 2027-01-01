class Solution:
    def frequencySort(self, s: str) -> str:
        dic={}
        dic=collections.Counter(s)
        print(dic)
        result=dict(sorted(dic.items(),key=lambda x:x[1],reverse=True))
        string=""
        print(result)
        for key,value in result.items():
            string+=(key*value)
        return string
        