class Solution:
    def groupThePeople(self, g: list[int]) -> list[list[int]]:
        dic={}
        for i in range(len(g)):
            if g[i] not in dic:
                dic[g[i]]=[]
                dic[g[i]].append(i)
            else:
                dic[g[i]].append(i)
        lst=[]
        for key,lists in dic.items():
            if len(lists)<=key:
                lst.append(lists)
            else:
                for i in range(0,len(lists),key):
                    lst.append((lists[i:i+key]))
        return lst
            
        