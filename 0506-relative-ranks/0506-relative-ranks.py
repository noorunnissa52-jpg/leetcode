class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        arr=sorted(score,reverse=True)
        rank={}
        for i in range(len(arr)):
            if i==0:
                rank[arr[i]]="Gold Medal"
            elif i==1:
                rank[arr[i]]="Silver Medal"
            elif i==2:
                rank[arr[i]]="Bronze Medal"
            else:
                rank[arr[i]]=str(i+1)
        result=[]
        for x in score:
            result.append(rank[x])
        return result