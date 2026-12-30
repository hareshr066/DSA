class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d=dict()
        dis=[]
        for i in arr:
            d[i]=d.get(i,0)+1
        for key,val in d.items():
            if val==1:
                dis.append(key)
        if len(dis)>=k:
            return dis[k-1]
        else :
            return ""

        